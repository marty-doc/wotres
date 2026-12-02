# gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget
- **Objects:** 34
- **Updated:** 2026-12-02 11:13:09

## Objects

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/player_satisfaction_rating/player_satisfaction_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IBattleResultsComponent", 
    "IBattleResultsService", 
    "PLAYER_SATISFACTION_RATING", 
    "PlayerSatisfactionWidget", 
    "PlayerSatisfactionWidgetMeta", 
    "RatingEnum", 
    "_CHOICE_TO_RATING_MAP", 
    "_RATING_TO_CHOICE_MAP", 
    "_logger", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setArenaUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent.setArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent"
}

**Additional Topics:** Battle Logic

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PLAYER_SATISFACTION_RATING

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PlayerSatisfactionWidget__battleResults", 
    "selectedChoice", 
    "setArenaUniqueID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PlayerSatisfactionWidgetMeta.PlayerSatisfactionWidgetMeta", 
    "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.selectedChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.setArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "selectedChoice"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choices, feedbackStrings, selectedChoice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.selectedChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum._member_type_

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
  "owner_class": "gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget._logger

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

## Relationships

- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PLAYER_SATISFACTION_RATING - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget - **INHERITS** -> gui.Scaleform.daapi.view.meta.PlayerSatisfactionWidgetMeta.PlayerSatisfactionWidgetMeta (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget - **INHERITS** -> gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidget.setArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.IBattleResultsComponent.setArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.PlayerSatisfactionWidgetMeta.as_setInitDataS (Runtime class dictionary)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum - **DECLARES_METHOD** -> gui.impl.lobby.player_satisfaction_rating.player_satisfaction_widget.RatingEnum._member_type_ (Runtime class dictionary)