# gui.impl.battle.battle_notifier.battle_notifier_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.battle.battle_notifier.battle_notifier_view
- **Objects:** 96
- **Updated:** 2026-12-02 11:06:05

## Objects

### gui.impl.battle.battle_notifier.battle_notifier_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ArenaType", 
    "BattleNotifierView", 
    "BattleNotifierViewModel", 
    "Currency", 
    "IGameplayLogic", 
    "R", 
    "ResultEnum", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_collectResults", 
    "_formatters", 
    "_logger", 
    "_randomBattleResults", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "getVehicleClassFromVehicleType", 
    "getVehicleType", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattleNotifierView__arenaLoaded", 
    "_BattleNotifierView__onPrebattleStateReached", 
    "_BattleNotifierView__onResultShown", 
    "_BattleNotifierView__prebattleStateReached", 
    "_BattleNotifierView__resultsQueue", 
    "_BattleNotifierView__uiReadyForData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillComponentModel", 
    "_finalize", 
    "_initialize", 
    "_sendNotificationData", 
    "addBattleResults", 
    "arenaLoadCompleted", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onPrebattleStateReached

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onResultShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._fillComponentModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._sendNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.addBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getBattleResult", 
    "getBattleStartTime", 
    "getCreditsAmount", 
    "getCrystalAmount", 
    "getExperienceAmount", 
    "getMapName", 
    "getVehicleClass", 
    "getVehicleName", 
    "getVehicleTier", 
    "onResultShown", 
    "setBattleResult", 
    "setBattleStartTime", 
    "setCreditsAmount", 
    "setCrystalAmount", 
    "setExperienceAmount", 
    "setMapName", 
    "setVehicleClass", 
    "setVehicleName", 
    "setVehicleTier"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCreditsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCrystalAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getExperienceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCreditsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCrystalAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setExperienceAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.Currency"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.Currency"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.Currency"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Timers and Scheduling

### gui.impl.battle.battle_notifier.battle_notifier_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "VICTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum._member_type_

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
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_notifier.battle_notifier_view._collectResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.battle.battle_notifier.battle_notifier_view._randomBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.deque"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_notifier.battle_notifier_view.getVehicleClassFromVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_notifier.battle_notifier_view.getVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.extend (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.appendleft (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.popleft (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.pop (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.remove (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.append (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.reverse (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.count (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.rotate (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.clear (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.deque.extendleft (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._finalize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._sendNotificationData (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onResultShown (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._initialize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_PROPERTY** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.arenaLoadCompleted (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onPrebattleStateReached (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.addBattleResults (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._fillComponentModel (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleTier (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCreditsAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleStartTime (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getMapName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleResult (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleClass (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleResult (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleStartTime (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setMapName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleTier (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleClass (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCrystalAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getExperienceAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCrystalAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setExperienceAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCreditsAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.stop (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.tick (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.start (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.battle.battle_notifier.battle_notifier_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.battle_notifier.battle_notifier_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.battle_notifier.battle_notifier_view - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum._member_type_ (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)