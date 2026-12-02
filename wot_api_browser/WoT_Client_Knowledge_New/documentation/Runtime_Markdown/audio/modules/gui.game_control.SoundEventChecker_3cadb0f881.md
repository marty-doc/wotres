# gui.game_control.SoundEventChecker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.game_control.SoundEventChecker
- **Objects:** 76
- **Updated:** 2026-12-02 11:05:10

## Objects

### gui.game_control.SoundEventChecker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/SoundEventChecker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Currency", 
    "IItemsCache", 
    "ISoundEventChecker", 
    "MONEY_UNDEFINED", 
    "Money", 
    "SoundEffectsId", 
    "SoundEventChecker", 
    "_EARN_MULTI_SOUNDS", 
    "_EARN_SINGLE_SOUNDS", 
    "_SPEND_MULTI_SOUNDS", 
    "_SPEND_SINGLE_SOUNDS", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "sf_lobby", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Currency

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.SoundEventChecker.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.SoundEventChecker.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.SoundEventChecker.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.SoundEventChecker.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.SoundEventChecker.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.ISoundEventChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.ISoundEventChecker.lockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.ISoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.ISoundEventChecker.unlockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.ISoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.SoundEventChecker.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.SoundEventChecker.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.SoundEventChecker.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEffectsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEffectsId.getEndBuildingProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, buildingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEffectsId"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEffectsId.getFortClanWarResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEffectsId"
}

**Additional Topics:** Clans and Team Play, Visual Effects, Equipment and Consumables, Events and Handlers

### gui.game_control.SoundEventChecker.SoundEventChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_SoundEventChecker__getSoundID", 
    "_SoundEventChecker__onStatsChanged", 
    "_SoundEventChecker__playAllSounds", 
    "_SoundEventChecker__playSound", 
    "_SoundEventChecker__stop", 
    "app", 
    "itemsCache", 
    "lockPlayingSounds", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISoundEventChecker"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__getSoundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencies, singleSounds, multiSounds, defSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__onStatsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playAllSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker.lockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.SoundEventChecker.unlockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.SoundEventChecker.SoundEventChecker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.SoundEventChecker.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

## Relationships

- gui.game_control.SoundEventChecker.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.game_control.SoundEventChecker - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.SoundEventChecker.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.SoundEventChecker.Money - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.Money.gold (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.getShortage (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.replace (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money._setValue (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.apply (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.Money.eventCoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.Money.equipCoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.iterallitems (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.getNegative (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.toMoneyTuple (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.hasMoney (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.get (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.Money.bpcoin (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.replaceAll (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.iteritems (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.copy (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.Money.crystal (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.getPositive (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.toAbs (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.getCurrency (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.isDefined (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.makeMoney (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.isCompound (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.extractMoneyDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money._Money__convert (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.isSet (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.Money.currencies (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.exchange (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.makeFrom (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.isCurrencyDefined (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money._copy (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.toNonNegative (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.toDictsList (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.toSignDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.getSetCurrencies (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.Money.credits (Runtime property descriptor)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.items (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.toDict (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Money - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Money.getSignValue (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **INHERITS** -> skeletons.gui.game_control.ISoundEventChecker (Runtime class __bases__)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playAllSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker.onLobbyStarted (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__stop (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__onStatsChanged (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__getSoundID (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker.onDisconnected (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.SoundEventChecker.app (Runtime property descriptor)
- gui.game_control.SoundEventChecker.SoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEventChecker._SoundEventChecker__playSound (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.SoundEventChecker.Currency - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Currency.currencyExternalName (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Currency.currencyInternalName (Runtime class dictionary)
- gui.game_control.SoundEventChecker.Currency - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.Currency.convertExternal (Runtime class dictionary)
- gui.game_control.SoundEventChecker - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.SoundEventChecker.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.SoundEventChecker.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.IItemsCache.items (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.SoundEventChecker.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.SoundEventChecker.IItemsCache - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.IItemsCache.update (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.IItemsCache.init (Runtime class dictionary)
- gui.game_control.SoundEventChecker.IItemsCache - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.SoundEventChecker.ISoundEventChecker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.SoundEventChecker.ISoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.ISoundEventChecker - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEffectsId - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.SoundEventChecker.SoundEffectsId - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.game_control.SoundEventChecker.SoundEffectsId - **DECLARES_METHOD** -> gui.game_control.SoundEventChecker.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)