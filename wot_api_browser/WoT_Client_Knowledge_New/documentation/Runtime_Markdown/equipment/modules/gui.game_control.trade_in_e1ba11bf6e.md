# gui.game_control.trade_in

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.trade_in
- **Objects:** 301
- **Updated:** 2026-12-02 11:05:32

## Objects

### gui.game_control.trade_in

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/trade_in.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "ConversionRule", 
    "Currency", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITradeInController", 
    "ItemPrice", 
    "MONEY_ZERO_GOLD", 
    "Money", 
    "NotificationPriorityLevel", 
    "R", 
    "REQ_CRITERIA", 
    "SystemMessages", 
    "TRADE_IN_CONFIG_NAME", 
    "TradeInConfig", 
    "TradeInController", 
    "TradeInDiscounts", 
    "TradeInInfo", 
    "TradeInState", 
    "UNDEFINED_ITEM_CD", 
    "VehicleBuyEvent", 
    "_TradeInEventBus", 
    "_TradeInInfoWithVehicles", 
    "_TradeInVehicle", 
    "_TradeInVehicleToBuy", 
    "_TradeInVehicleToSell", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "cached_property", 
    "contextmanager", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.trade_in.ConversionRule

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ConversionRule(freeExchange, sellPriceFactor, accessToken, checkVehicleAscendingLevels, visibleToEveryone, allowToBuyNotInShopVehicles)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accessToken", 
    "allowToBuyNotInShopVehicles", 
    "checkVehicleAscendingLevels", 
    "freeExchange", 
    "sellPriceFactor", 
    "visibleToEveryone"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.trade_in.ConversionRule._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ConversionRule._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ConversionRule object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ConversionRule._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ConversionRule object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ConversionRule.accessToken

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ConversionRule.allowToBuyNotInShopVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.game_control.trade_in.ConversionRule.checkVehicleAscendingLevels

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in.ConversionRule.freeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ConversionRule.sellPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ConversionRule.visibleToEveryone

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ConversionRule"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.trade_in.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.game_control.trade_in.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.trade_in.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.trade_in.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Enum"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Enum"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.game_control.trade_in.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.game_control.trade_in.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.game_control.trade_in.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.trade_in.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.game_control.trade_in.IItemsCache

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

**Additional Topics:** User Interface

### gui.game_control.trade_in.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.trade_in.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.trade_in.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.trade_in.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.trade_in.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.ITradeInController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.trade_in.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.trade_in.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation, Vehicles

### gui.game_control.trade_in.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ItemPrice"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ItemPrice"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ItemPrice"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ItemPrice"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.trade_in.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ItemPrice"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.ItemPrice"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.ItemPrice"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money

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

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.trade_in.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.trade_in.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.trade_in.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.Money"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.trade_in.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.trade_in.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.game_control.trade_in.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### gui.game_control.trade_in.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.trade_in.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.trade_in.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.game_control.trade_in.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.game_control.trade_in.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in.TRADE_IN_CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

trade_in_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.trade_in.TradeInConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allAccessTokenSet", 
    "getSellPriceFactorFor", 
    "getTradeInInfoByVehicleToSell", 
    "getTradeInInfosByVehicleToBuy", 
    "getVehiclesInGroup", 
    "hasOfferVisibleForEveryone", 
    "itemsCache", 
    "lobbyContext", 
    "tradeInInfoList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.trade_in.TradeInConfig.getSellPriceFactorFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInConfig"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.trade_in.TradeInConfig.getTradeInInfoByVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInConfig"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.game_control.trade_in.TradeInConfig.getTradeInInfosByVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInConfig"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.game_control.trade_in.TradeInConfig.getVehiclesInGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInConfig"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.game_control.trade_in.TradeInController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_TradeInController__canSetVehicleToBuy", 
    "_TradeInController__canSetVehicleToSell", 
    "_TradeInController__changeCachedState", 
    "_TradeInController__clearCache", 
    "_TradeInController__clearConfig", 
    "_TradeInController__fillCache", 
    "_TradeInController__fillConfig", 
    "_TradeInController__onServerSettingsChanged", 
    "_TradeInController__onSync", 
    "_TradeInController__resetSelectedVehiclesIfNeeded", 
    "_onTokensUpdated", 
    "addTradeInPriceIfNeeded", 
    "eventsCache", 
    "fini", 
    "getActionExpirationTime", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTokenExpirationTime", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "init", 
    "isEnabled", 
    "itemsCache", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.ITradeInController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController._TradeInController__canSetVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleToBuyCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController._TradeInController__canSetVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleToSellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController._TradeInController__changeCachedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController._TradeInController__clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController._TradeInController__clearConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.trade_in.TradeInController._TradeInController__fillCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController._TradeInController__fillConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.trade_in.TradeInController._TradeInController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.trade_in.TradeInController._TradeInController__onSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateReason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController._TradeInController__resetSelectedVehiclesIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController._onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.getActionExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.trade_in.TradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.getTokenExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.trade_in.TradeInController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.trade_in.TradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.trade_in.TradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation, Vehicles

### gui.game_control.trade_in.TradeInDiscounts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "hasMultipleTradeOffs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInDiscounts.hasMultipleTradeOffs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.TradeInDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TradeInInfo(sellGroupId, buyGroupId, conversionRule)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "buyGroupId", 
    "conversionRule", 
    "sellGroupId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInInfo"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TradeInInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInInfo"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TradeInInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInInfo"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInInfo.buyGroupId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.TradeInInfo"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInInfo.conversionRule

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.TradeInInfo"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInInfo.sellGroupId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in.TradeInInfo"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "UNAVAILABLE", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.TradeInState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in.TradeInState"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.VehicleBuyEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.game_control.trade_in._TradeInEventBus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "call", 
    "commitTransaction", 
    "getTransaction", 
    "startTransaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.trade_in._TradeInEventBus.call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in._TradeInEventBus"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.game_control.trade_in._TradeInEventBus.commitTransaction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in._TradeInEventBus"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.trade_in._TradeInEventBus.getTransaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in._TradeInEventBus"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.trade_in._TradeInEventBus.startTransaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in._TradeInEventBus"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.trade_in._TradeInInfoWithVehicles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in._TradeInVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isSelected", 
    "itemsCache", 
    "vehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in._TradeInVehicle.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.trade_in._TradeInVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in._TradeInVehicle.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.trade_in._TradeInVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in._TradeInVehicleToBuy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.game_control.trade_in._TradeInVehicle"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in._TradeInVehicleToSell

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.game_control.trade_in._TradeInVehicle"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.trade_in._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_control.trade_in.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.trade_in.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.trade_in.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.trade_in.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.trade_in.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.trade_in.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.trade_in.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.trade_in._TradeInVehicleToSell - **INHERITS** -> gui.game_control.trade_in._TradeInVehicle (Runtime class __bases__)
- gui.game_control.trade_in.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.TradeInController - **INHERITS** -> skeletons.gui.game_control.ITradeInController (Runtime class __bases__)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__clearConfig (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.fini (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getTradeInPrice (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__canSetVehicleToSell (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getTokenExpirationTime (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.isEnabled (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__fillConfig (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.init (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__resetSelectedVehiclesIfNeeded (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__fillCache (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getExpirationTime (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.onDisconnected (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.onLobbyInited (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._onTokensUpdated (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__changeCachedState (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__canSetVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__clearCache (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getConfig (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController._TradeInController__onSync (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInController.getActionExpirationTime (Runtime class dictionary)
- gui.game_control.trade_in.TradeInConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.TradeInConfig - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInConfig.getSellPriceFactorFor (Runtime class dictionary)
- gui.game_control.trade_in.TradeInConfig - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInConfig.getTradeInInfosByVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInConfig - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInConfig.getVehiclesInGroup (Runtime class dictionary)
- gui.game_control.trade_in.TradeInConfig - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInConfig.getTradeInInfoByVehicleToSell (Runtime class dictionary)
- gui.game_control.trade_in - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.trade_in._TradeInInfoWithVehicles - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.TradeInInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.trade_in.TradeInInfo - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInInfo._make (Runtime class dictionary)
- gui.game_control.trade_in.TradeInInfo - **DECLARES_PROPERTY** -> gui.game_control.trade_in.TradeInInfo.conversionRule (Runtime property descriptor)
- gui.game_control.trade_in.TradeInInfo - **DECLARES_PROPERTY** -> gui.game_control.trade_in.TradeInInfo.sellGroupId (Runtime property descriptor)
- gui.game_control.trade_in.TradeInInfo - **DECLARES_PROPERTY** -> gui.game_control.trade_in.TradeInInfo.buyGroupId (Runtime property descriptor)
- gui.game_control.trade_in.TradeInInfo - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInInfo._replace (Runtime class dictionary)
- gui.game_control.trade_in.TradeInInfo - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInInfo._asdict (Runtime class dictionary)
- gui.game_control.trade_in.TradeInDiscounts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.TradeInDiscounts - **DECLARES_PROPERTY** -> gui.game_control.trade_in.TradeInDiscounts.hasMultipleTradeOffs (Runtime property descriptor)
- gui.game_control.trade_in.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.trade_in - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.trade_in.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.trade_in.Currency - **DECLARES_METHOD** -> gui.game_control.trade_in.Currency.currencyExternalName (Runtime class dictionary)
- gui.game_control.trade_in.Currency - **DECLARES_METHOD** -> gui.game_control.trade_in.Currency.currencyInternalName (Runtime class dictionary)
- gui.game_control.trade_in.Currency - **DECLARES_METHOD** -> gui.game_control.trade_in.Currency.convertExternal (Runtime class dictionary)
- gui.game_control.trade_in.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.trade_in.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.trade_in.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IItemsCache.items (Runtime property descriptor)
- gui.game_control.trade_in.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.trade_in.IItemsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IItemsCache.update (Runtime class dictionary)
- gui.game_control.trade_in.IItemsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.trade_in.IItemsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IItemsCache.init (Runtime class dictionary)
- gui.game_control.trade_in.IItemsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.isEnabled (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getConfig (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.game_control.trade_in.ITradeInController - **DECLARES_METHOD** -> gui.game_control.trade_in.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.game_control.trade_in.TradeInState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.trade_in.TradeInState - **DECLARES_METHOD** -> gui.game_control.trade_in.TradeInState._member_type_ (Runtime class dictionary)
- gui.game_control.trade_in._TradeInEventBus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in._TradeInEventBus - **DECLARES_METHOD** -> gui.game_control.trade_in._TradeInEventBus.call (Runtime class dictionary)
- gui.game_control.trade_in._TradeInEventBus - **DECLARES_METHOD** -> gui.game_control.trade_in._TradeInEventBus.commitTransaction (Runtime class dictionary)
- gui.game_control.trade_in._TradeInEventBus - **DECLARES_METHOD** -> gui.game_control.trade_in._TradeInEventBus.startTransaction (Runtime class dictionary)
- gui.game_control.trade_in._TradeInEventBus - **DECLARES_METHOD** -> gui.game_control.trade_in._TradeInEventBus.getTransaction (Runtime class dictionary)
- gui.game_control.trade_in._TradeInVehicleToBuy - **INHERITS** -> gui.game_control.trade_in._TradeInVehicle (Runtime class __bases__)
- gui.game_control.trade_in - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.trade_in.VehicleBuyEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.game_control.trade_in.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.start (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.trade_in.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.init (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.update (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.trade_in.IEventsCache - **DECLARES_METHOD** -> gui.game_control.trade_in.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.trade_in.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.trade_in - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.trade_in.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.Enum - **DECLARES_METHOD** -> gui.game_control.trade_in.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.trade_in.Enum - **DECLARES_METHOD** -> gui.game_control.trade_in.Enum._convert (Runtime class dictionary)
- gui.game_control.trade_in.ConversionRule - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.trade_in.ConversionRule - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ConversionRule.visibleToEveryone (Runtime property descriptor)
- gui.game_control.trade_in.ConversionRule - **DECLARES_METHOD** -> gui.game_control.trade_in.ConversionRule._make (Runtime class dictionary)
- gui.game_control.trade_in.ConversionRule - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ConversionRule.freeExchange (Runtime property descriptor)
- gui.game_control.trade_in.ConversionRule - **DECLARES_METHOD** -> gui.game_control.trade_in.ConversionRule._replace (Runtime class dictionary)
- gui.game_control.trade_in.ConversionRule - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ConversionRule.allowToBuyNotInShopVehicles (Runtime property descriptor)
- gui.game_control.trade_in.ConversionRule - **DECLARES_METHOD** -> gui.game_control.trade_in.ConversionRule._asdict (Runtime class dictionary)
- gui.game_control.trade_in.ConversionRule - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ConversionRule.checkVehicleAscendingLevels (Runtime property descriptor)
- gui.game_control.trade_in.ConversionRule - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ConversionRule.accessToken (Runtime property descriptor)
- gui.game_control.trade_in.ConversionRule - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ConversionRule.sellPriceFactor (Runtime property descriptor)
- gui.game_control.trade_in - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.trade_in._TradeInVehicle - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in._TradeInVehicle - **DECLARES_METHOD** -> gui.game_control.trade_in._TradeInVehicle.isSelected (Runtime class dictionary)
- gui.game_control.trade_in._TradeInVehicle - **DECLARES_PROPERTY** -> gui.game_control.trade_in._TradeInVehicle.vehicle (Runtime property descriptor)
- gui.game_control.trade_in.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.trade_in.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.trade_in.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.trade_in.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.game_control.trade_in.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.game_control.trade_in.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.Money - **DECLARES_PROPERTY** -> gui.game_control.trade_in.Money.gold (Runtime property descriptor)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.getShortage (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.replace (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money._setValue (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.apply (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_PROPERTY** -> gui.game_control.trade_in.Money.eventCoin (Runtime property descriptor)
- gui.game_control.trade_in.Money - **DECLARES_PROPERTY** -> gui.game_control.trade_in.Money.equipCoin (Runtime property descriptor)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.iterallitems (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.getNegative (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.toMoneyTuple (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.hasMoney (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.get (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_PROPERTY** -> gui.game_control.trade_in.Money.bpcoin (Runtime property descriptor)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.replaceAll (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.iteritems (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.copy (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_PROPERTY** -> gui.game_control.trade_in.Money.crystal (Runtime property descriptor)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.getPositive (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.toAbs (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.getCurrency (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.isDefined (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.makeMoney (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.isCompound (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.extractMoneyDict (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money._Money__convert (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.isSet (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_PROPERTY** -> gui.game_control.trade_in.Money.currencies (Runtime property descriptor)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.exchange (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.makeFrom (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.isCurrencyDefined (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money._copy (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.toNonNegative (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.toDictsList (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.toSignDict (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.getSetCurrencies (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_PROPERTY** -> gui.game_control.trade_in.Money.credits (Runtime property descriptor)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.items (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.toDict (Runtime class dictionary)
- gui.game_control.trade_in.Money - **DECLARES_METHOD** -> gui.game_control.trade_in.Money.getSignValue (Runtime class dictionary)
- gui.game_control.trade_in - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.trade_in.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.trade_in.ItemPrice - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ItemPrice.price (Runtime property descriptor)
- gui.game_control.trade_in.ItemPrice - **DECLARES_METHOD** -> gui.game_control.trade_in.ItemPrice.getCurrency (Runtime class dictionary)
- gui.game_control.trade_in.ItemPrice - **DECLARES_METHOD** -> gui.game_control.trade_in.ItemPrice.isDefined (Runtime class dictionary)
- gui.game_control.trade_in.ItemPrice - **DECLARES_PROPERTY** -> gui.game_control.trade_in.ItemPrice.defPrice (Runtime property descriptor)
- gui.game_control.trade_in.ItemPrice - **DECLARES_METHOD** -> gui.game_control.trade_in.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.game_control.trade_in.ItemPrice - **DECLARES_METHOD** -> gui.game_control.trade_in.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.game_control.trade_in.ItemPrice - **DECLARES_METHOD** -> gui.game_control.trade_in.ItemPrice.isActionPrice (Runtime class dictionary)