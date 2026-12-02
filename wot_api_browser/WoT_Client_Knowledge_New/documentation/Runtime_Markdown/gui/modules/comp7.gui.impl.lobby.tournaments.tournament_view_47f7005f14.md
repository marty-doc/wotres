# comp7.gui.impl.lobby.tournaments.tournament_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tournaments.tournament_view
- **Objects:** 155
- **Updated:** 2026-12-02 10:58:24

## Objects

### comp7.gui.impl.lobby.tournaments.tournament_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tournaments/tournament_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "CallbackDelayer", 
    "IExternalLinksController", 
    "IIngameTournamentController", 
    "IngameTournamentBracketType", 
    "IngameTournamentLogoSize", 
    "IngameTournamentMatchState", 
    "IngameTournamentType", 
    "IngameTournamentUrlType", 
    "MatchModel", 
    "MatchStage", 
    "MatchState", 
    "ONE_MINUTE", 
    "OverviewState", 
    "PageState", 
    "Streaming", 
    "TeamModel", 
    "TournamentView", 
    "TournamentViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getServerUTCTime", 
    "logging", 
    "random", 
    "showHangar", 
    "typing"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getCurrentShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getNextShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getOfferGiftsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTokenStoreOpeningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentShowmatchPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.isTournamentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openOfferGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType, overrideOnBackCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.requestTournamentWGCGData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.setIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DE", 
    "RR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EXTRA_LARGE", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "IN_LIVE", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DOUYIN", 
    "HUYA", 
    "TWITCH", 
    "YOUTUBE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getBestOf", 
    "getMatchStage", 
    "getMatchState", 
    "getPhase", 
    "getRound", 
    "getStartOfMatchTimestamp", 
    "getTeam1Type", 
    "getTeam2Type", 
    "setBestOf", 
    "setMatchStage", 
    "setMatchState", 
    "setPhase", 
    "setRound", 
    "setStartOfMatchTimestamp", 
    "team1", 
    "team2"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getBestOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getRound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getStartOfMatchTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam1Type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam2Type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setBestOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setRound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setStartOfMatchTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team1

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "LIVE", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.MatchState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.MatchState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ERROR", 
    "FINALRESULT", 
    "LIVE", 
    "SCHEDULE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.PageState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTENT", 
    "LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.PageState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.PageState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.Streaming

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DOUYIN", 
    "HUYA", 
    "TWITCH", 
    "YOUTUBE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.Streaming._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.Streaming"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getLogosType", 
    "getPrize", 
    "getScore", 
    "getSharedPositionFrom", 
    "getSharedPositionTo", 
    "getTeamName", 
    "logos", 
    "setPrize", 
    "setScore", 
    "setSharedPositionFrom", 
    "setSharedPositionTo", 
    "setTeamName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getLogosType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getPrize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getTeamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.logos

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setPrize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setTeamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillMatchData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchModel, matchData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillStreamingTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillTeamData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__getOverviewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onGoToShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamTwo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__pollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__setUpdateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__updateTournamentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getMatchStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onGoToTokenStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_initialize", 
    "getFundDistribution", 
    "getFundDistributionType", 
    "getIsDynamicPrizePool", 
    "getIsRefreshing", 
    "getLastPrizePoolUpdate", 
    "getOverviewState", 
    "getPageState", 
    "getPrizeFund", 
    "getSchedule", 
    "getScheduleType", 
    "getServerTimestamp", 
    "getStreamingWithDrops", 
    "getStreamingWithoutDrops", 
    "getTokenStoreAvailabilityTimestamp", 
    "onClose", 
    "onGoToShop", 
    "onGoToTokenStore", 
    "onRefresh", 
    "onWatchStreamingOne", 
    "onWatchStreamingTwo", 
    "pollServerTime", 
    "setFundDistribution", 
    "setIsDynamicPrizePool", 
    "setIsRefreshing", 
    "setLastPrizePoolUpdate", 
    "setOverviewState", 
    "setPageState", 
    "setPrizeFund", 
    "setSchedule", 
    "setServerTimestamp", 
    "setStreamingWithDrops", 
    "setStreamingWithoutDrops", 
    "setTokenStoreAvailabilityTimestamp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistribution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistributionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsDynamicPrizePool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsRefreshing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getLastPrizePoolUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getOverviewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPageState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPrizeFund

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getSchedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getScheduleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getServerTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithDrops

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithoutDrops

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getTokenStoreAvailabilityTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setFundDistribution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsDynamicPrizePool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsRefreshing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setLastPrizePoolUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setOverviewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPageState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPrizeFund

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setSchedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setServerTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithDrops

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithoutDrops

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setTokenStoreAvailabilityTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tournaments.tournament_view._logger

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.tournaments.tournament_view.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.tournaments.tournament_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage

## Relationships

- comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewFlags.getViewType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__setUpdateCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onTournamentWGCGDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillStreamingTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillTeamData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__pollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillMatchData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onGoToShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__fillModelData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__updateTournamentData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamTwo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__getOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView._TournamentView__onWatchStreamOne (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view - **IMPORTS** -> random (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.tournament_view.PageState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.PageState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.PageState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.OverviewState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentLogoSize._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getTeamName (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setPrize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setTeamName (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getLogosType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionTo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.logos (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getSharedPositionTo (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setSharedPositionFrom (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.getPrize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TeamModel.setScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentMatchState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentUrlType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.Streaming - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.Streaming - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.Streaming._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getPhase (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setBestOf (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setRound (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setMatchState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getRound (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getStartOfMatchTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getBestOf (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getMatchStage (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam2Type (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.getTeam1Type (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setStartOfMatchTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team1 (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.team2 (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel.setPhase (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.MatchStage._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistribution (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPrizeFund (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setTokenStoreAvailabilityTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPageState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsDynamicPrizePool (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setFundDistribution (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsDynamicPrizePool (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getTokenStoreAvailabilityTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getPageState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getIsRefreshing (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getOverviewState (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setSchedule (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithoutDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setLastPrizePoolUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getStreamingWithDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getSchedule (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setIsRefreshing (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getFundDistributionType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setPrizeFund (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.setStreamingWithoutDrops (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getScheduleType (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentViewModel.getLastPrizePoolUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IngameTournamentBracketType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.getURL (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.externalAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tournaments.tournament_view.IExternalLinksController.open (Runtime class dictionary)