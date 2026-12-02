# gui.shop

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shop
- **Objects:** 93
- **Updated:** 2026-12-02 11:17:36

## Objects

### gui.shop

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shop.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "Currency", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "GameSeasonType", 
    "GoldPurchaseReason", 
    "IItemsCache", 
    "ITradeInController", 
    "Origin", 
    "R", 
    "RentType", 
    "SFViewLoadParams", 
    "SHOP_RENT_SEASON_TYPE_MAP", 
    "SHOP_RENT_TYPE_MAP", 
    "Source", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "_ProductInfo", 
    "_getParams", 
    "_logger", 
    "_makeBuyItemUrl", 
    "_showBlurredWebOverlay", 
    "_showOverlayWebStoreDefault", 
    "absolute_import", 
    "adisp_process", 
    "canBuyGoldForItemThroughWeb", 
    "canBuyGoldForVehicleThroughWeb", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getGUIPrice", 
    "helpers", 
    "logging", 
    "makeBrowserParams", 
    "namedtuple", 
    "showBattleBooster", 
    "showBlueprintsExchangeOverlay", 
    "showBuyBonBattleBooster", 
    "showBuyCreditsBattleBooster", 
    "showBuyEquipment", 
    "showBuyGoldForBattlePass", 
    "showBuyGoldForBattlePassLevels", 
    "showBuyGoldForBerth", 
    "showBuyGoldForBundle", 
    "showBuyGoldForCrew", 
    "showBuyGoldForCustomization", 
    "showBuyGoldForEquipment", 
    "showBuyGoldForLootboxReroll", 
    "showBuyGoldForPersonalReserves", 
    "showBuyGoldForRentWebOverlay", 
    "showBuyGoldForSlot", 
    "showBuyGoldForVehicleWebOverlay", 
    "showBuyGoldForXpWebOverlay", 
    "showBuyGoldWebOverlay", 
    "showBuyItemOverlayWebView", 
    "showBuyItemWebView", 
    "showBuyOptionalDevice", 
    "showBuyPersonalReservesOverlay", 
    "showBuyProductOverlay", 
    "showIngameShop", 
    "showRentProductOverlay", 
    "showTradeOffOverlay"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.Currency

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

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.shop.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Store and Purchases

### gui.shop.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.shop.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.shop.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.shop.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.GoldPurchaseReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_PASS", 
    "BATTLE_PASS_LEVELS", 
    "BERTH", 
    "BUNDLE", 
    "CREW", 
    "CUSTOMIZATION", 
    "EQUIPMENT", 
    "MASTERY_REWARD", 
    "PERSONAL_RESERVES", 
    "PET", 
    "RENT", 
    "SACK", 
    "SLOT", 
    "VEHICLE", 
    "XP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop.IItemsCache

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

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shop.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shop.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shop.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shop.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.shop.ITradeInController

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

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.shop.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.shop.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Store and Purchases

### gui.shop.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.shop.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.shop.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.shop.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface

### gui.shop.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.shop.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### gui.shop.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation, Store and Purchases

### gui.shop.Origin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "HANGAR_BONS_SCREEN", 
    "HANGAR_TOP_MENU", 
    "HERO_TANK", 
    "STORAGE", 
    "WITHOUT_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Store and Purchases

### gui.shop.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.SFViewLoadParams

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

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shop.SFViewLoadParams"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.Source

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EXTERNAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.URLMacros"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.URLMacros"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.URLMacros"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.URLMacros"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop.URLMacros"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop._ProductInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ProductInfo(price, href, method)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "href", 
    "method", 
    "price"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop._ProductInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop._ProductInfo"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop._ProductInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ProductInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop._ProductInfo"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop._ProductInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ProductInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shop._ProductInfo"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop._ProductInfo.href

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shop._ProductInfo"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop._ProductInfo.method

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shop._ProductInfo"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop._ProductInfo.price

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shop._ProductInfo"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop._getParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Store and Purchases

### gui.shop._makeBuyItemUrl

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop._showBlurredWebOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop._showOverlayWebStoreDefault

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shop.canBuyGoldForItemThroughWeb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.canBuyGoldForVehicleThroughWeb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shop.getGUIPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.makeBrowserParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (waitingMessage=0, isModal=False, isHidden=False, bgAlpha=1.0, isCloseBtnVisible=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBattleBooster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shop.showBlueprintsExchangeOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=, parent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyBonBattleBooster

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shop.showBuyCreditsBattleBooster

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shop.showBuyEquipment

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldForBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.shop.showBuyGoldForBattlePassLevels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.shop.showBuyGoldForBerth

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldForBundle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop.showBuyGoldForCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases

### gui.shop.showBuyGoldForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Store and Purchases

### gui.shop.showBuyGoldForEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldForLootboxReroll

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldForPersonalReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldForRentWebOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice, intCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldForSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldForVehicleWebOverlay

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shop.showBuyGoldForXpWebOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyGoldWebOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyItemOverlayWebView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyItemWebView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyOptionalDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shop.showBuyPersonalReservesOverlay

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shop.showBuyProductOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop.showIngameShop

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Graphics and Rendering, Store and Purchases

### gui.shop.showRentProductOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, User Interface

### gui.shop.showTradeOffOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- gui.shop.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shop.URLMacros - **DECLARES_METHOD** -> gui.shop.URLMacros.parse (Runtime class dictionary)
- gui.shop.URLMacros - **DECLARES_METHOD** -> gui.shop.URLMacros.clear (Runtime class dictionary)
- gui.shop.URLMacros - **DECLARES_METHOD** -> gui.shop.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.shop.URLMacros - **DECLARES_METHOD** -> gui.shop.URLMacros.hasMarcos (Runtime class dictionary)
- gui.shop.URLMacros - **DECLARES_METHOD** -> gui.shop.URLMacros._replace (Runtime class dictionary)
- gui.shop._ProductInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shop._ProductInfo - **DECLARES_METHOD** -> gui.shop._ProductInfo._make (Runtime class dictionary)
- gui.shop._ProductInfo - **DECLARES_PROPERTY** -> gui.shop._ProductInfo.price (Runtime property descriptor)
- gui.shop._ProductInfo - **DECLARES_METHOD** -> gui.shop._ProductInfo._replace (Runtime class dictionary)
- gui.shop._ProductInfo - **DECLARES_PROPERTY** -> gui.shop._ProductInfo.href (Runtime property descriptor)
- gui.shop._ProductInfo - **DECLARES_METHOD** -> gui.shop._ProductInfo._asdict (Runtime class dictionary)
- gui.shop._ProductInfo - **DECLARES_PROPERTY** -> gui.shop._ProductInfo.method (Runtime property descriptor)
- gui.shop.Source - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shop - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.shop.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.isEnabled (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getConfig (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.shop.ITradeInController - **DECLARES_METHOD** -> gui.shop.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.shop.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shop.Currency - **DECLARES_METHOD** -> gui.shop.Currency.currencyExternalName (Runtime class dictionary)
- gui.shop.Currency - **DECLARES_METHOD** -> gui.shop.Currency.currencyInternalName (Runtime class dictionary)
- gui.shop.Currency - **DECLARES_METHOD** -> gui.shop.Currency.convertExternal (Runtime class dictionary)
- gui.shop - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shop.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shop.IItemsCache - **DECLARES_PROPERTY** -> gui.shop.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shop.IItemsCache - **DECLARES_PROPERTY** -> gui.shop.IItemsCache.items (Runtime property descriptor)
- gui.shop.IItemsCache - **DECLARES_PROPERTY** -> gui.shop.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shop.IItemsCache - **DECLARES_METHOD** -> gui.shop.IItemsCache.update (Runtime class dictionary)
- gui.shop.IItemsCache - **DECLARES_METHOD** -> gui.shop.IItemsCache.fini (Runtime class dictionary)
- gui.shop.IItemsCache - **DECLARES_METHOD** -> gui.shop.IItemsCache.init (Runtime class dictionary)
- gui.shop.IItemsCache - **DECLARES_METHOD** -> gui.shop.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shop.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.shop.Origin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shop - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shop.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shop.GoldPurchaseReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shop - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shop - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers (Runtime module namespace reference)
- gui.shop.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shop.GameSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shop.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shop.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.shop.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.shop.SFViewLoadParams.uiImpl (Runtime property descriptor)