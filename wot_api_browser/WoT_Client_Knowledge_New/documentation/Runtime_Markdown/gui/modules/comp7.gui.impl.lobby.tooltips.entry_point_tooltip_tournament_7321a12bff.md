# comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament
- **Objects:** 66
- **Updated:** 2026-12-02 10:58:22

## Objects

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/entry_point_tooltip_tournament.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Comp7TournamentEntryPointTooltip", 
    "IIngameTournamentController", 
    "IngameTournamentState", 
    "R", 
    "TournamentEntryPointTooltipModel", 
    "TournamentName", 
    "TournamentState", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getServerUTCTime", 
    "round_py2_style_int", 
    "typing"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7TournamentEntryPointTooltip__ingameTournamentController", 
    "_Comp7TournamentEntryPointTooltip__tournamentStateTooltipStateMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_onStatusTick", 
    "_onStatusUpdated", 
    "_updateState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController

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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getCurrentShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getNextShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getOfferGiftsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTokenStoreOpeningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentShowmatchPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.isTournamentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openOfferGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType, overrideOnBackCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.requestTournamentWGCGData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.setIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BETWEEN_SHOWMATCHES", 
    "FINISHED", 
    "INTRO", 
    "IN_PROGRESS", 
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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.R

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

**Additional Topics:** XML and Game Configuration, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getEndTimestamp", 
    "getStartTimestamp", 
    "getState", 
    "getTimeLeftUntilLiveMatch", 
    "getTimeLeftUntilNextShowMatchDay", 
    "getTournamentName", 
    "setEndTimestamp", 
    "setStartTimestamp", 
    "setState", 
    "setTimeLeftUntilLiveMatch", 
    "setTimeLeftUntilNextShowMatchDay", 
    "setTournamentName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getStartTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTournamentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setStartTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTournamentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName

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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BETWEENSHOWMATCHES", 
    "FINISHED", 
    "LIVE", 
    "STARTINGSOON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl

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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings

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

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Vehicle Customization, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._updateState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.Comp7TournamentEntryPointTooltip._onStatusTick (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IngameTournamentState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getEndTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTournamentName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setEndTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTournamentName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getStartTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.setStartTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.entry_point_tooltip_tournament.TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay (Runtime class dictionary)