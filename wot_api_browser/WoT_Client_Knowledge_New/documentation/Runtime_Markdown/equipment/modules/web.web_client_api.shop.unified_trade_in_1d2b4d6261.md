# web.web_client_api.shop.unified_trade_in

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web.web_client_api.shop.unified_trade_in
- **Objects:** 335
- **Updated:** 2026-12-02 11:23:45

## Objects

### web.web_client_api.shop.unified_trade_in

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/unified_trade_in.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "Field", 
    "FormatterField", 
    "IItemsCache", 
    "ITradeInController", 
    "TradeInFormatter", 
    "TradeInShopVehicleStates", 
    "UNDEFINED_ITEM_CD", 
    "UnifiedTradeInWebApiMixin", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "W2CSchema", 
    "_SelectedVehicleSchema", 
    "absolute_import", 
    "dependency", 
    "formatters", 
    "shared_events", 
    "typing", 
    "viewvalues", 
    "w2c"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.FormatterField

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Field(name, getter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "getter", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.FormatterField._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.FormatterField._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Field object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.FormatterField._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Field object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.FormatterField.getter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.FormatterField.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.FormatterField"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.IItemsCache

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

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Entities and Components

### web.web_client_api.shop.unified_trade_in.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases

### web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.ITradeInController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Security and Validation, Store and Purchases

### web.web_client_api.shop.unified_trade_in.TradeInFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.TradeInFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.TradeInFormatter"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.TradeInShopVehicleStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DAMAGED", 
    "IN_BATTLE", 
    "IN_TACTICAL_UNIT", 
    "OK", 
    "UNSUITABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLIENT_TO_SHOP_VEHICLE_STATES", 
    "_getBuyVehicleFormatter", 
    "_getSellVehicleFormatter", 
    "_itemsCache", 
    "_tradeIn", 
    "executeUnifiedTradeIn", 
    "getUnifiedTradeInEnabled", 
    "getUnifiedTradeInInfo", 
    "setUnifiedTradeInVehicleToBuy", 
    "setUnifiedTradeInVehicleToSell"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getBuyVehicleFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getSellVehicleFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.executeUnifiedTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.VIEW_ALIAS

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

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles, Vehicle Physics and Movement

### web.web_client_api.shop.unified_trade_in.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Turrets and Guns, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Turrets and Guns

### web.web_client_api.shop.unified_trade_in.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Turrets and Guns, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Hangar and Garage, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Events and Handlers

### web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

### web.web_client_api.shop.unified_trade_in.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Progression and Economy, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Animation, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles, Vehicle Physics and Movement

### web.web_client_api.shop.unified_trade_in.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Turrets and Guns, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.unified_trade_in.Vehicle"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.unified_trade_in._SelectedVehicleSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicleCompactDescriptor"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.unified_trade_in.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### web.web_client_api.shop.unified_trade_in.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

## Relationships

- web.web_client_api.shop.unified_trade_in.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.Field - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Field - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.TradeInShopVehicleStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.unified_trade_in.TradeInFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.TradeInFormatter - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.TradeInFormatter.format (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api.shop.unified_trade_in - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.shop.unified_trade_in.FormatterField - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.FormatterField - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.FormatterField.name (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.FormatterField - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.FormatterField._make (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.FormatterField - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.FormatterField._replace (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.FormatterField - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.FormatterField.getter (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.FormatterField - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.FormatterField._asdict (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in._SelectedVehicleSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.typeDescr (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoReturn (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasTurrets (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.roleLabel (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.radio (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRentPromotion (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.lastCrew (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._getShortInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isGroupReady (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getExtraIconInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.roleActions (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.consumables (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsActive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.searchableShortUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.settings (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.gun (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.initCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRestoreAvailable (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getAnchors (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__createModules (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.clanLock (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.optDevices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.postProgression (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgressionItem (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionExists (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isWheeledTech (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.tags (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._buildCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.searchableUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isSelected (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isPostProgressionActive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.mayRent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getNewC11nItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasNationGroup (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.miscAttrs (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.setOutfits (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isEvent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isPurchased (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRepair (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.chassis (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoadFull (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.typeBigIconResource (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.bonuses (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._compare (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.buyPrices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isStorageHidden (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.canSell (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.tradeOffPrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isWotPlus (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.checkUndamagedState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.turret (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isInBattle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getGUIEmblemID (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.lock (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isCollectible (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.type (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.engine (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupIdx (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isInUnit (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.iconContour (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getPerfectCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.battleBoosters (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.repairCost (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.canNotBeSold (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.setupLayouts (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getMechanics (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.discountPercentage (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isEarnCrystals (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasConsumables (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAwaitingBattle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._parserOptDevs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.roleActionsLabels (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToFight (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isScout (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotExists (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.restorePrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getSimilarCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isFreeXpReserve (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.typeOfLockingArena (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rotationGroupNum (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isCrewLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.longUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isXPToTman (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.setCustomState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquipFull (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoEmpty (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasStyle (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.typeUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasBattleTurrets (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.currentSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.clearCustomState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftTime (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isFavorite (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.iconSmall (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasLockMode (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isObserver (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRecentlyRestored (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasRentPackages (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.unlockedBy (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.canTradeIn (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isExternalRent (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isBroken (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.maxRentDuration (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.crew (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRented (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoEquip (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isSecret (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.ammoMinSize (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isCrewHidden (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRestorePossible (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.iconUniqueLight (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.postProgressionAvailability (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.dailyXPFactor (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentCompensation (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescr (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isPremiumIGR (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.name (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isTelecomDealOver (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.level (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.canTradeOff (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasOptionalDevices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackage (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isPreviewAllowed (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoRentStyle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isPremium (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasLimitedRestore (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isFreeExchange (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.groupIDs (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isTelecom (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isUnique (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isTradeInAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasModulesToSelect (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.health (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.setCustomOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.invID (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentalIsOver (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.ammoMaxSize (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentLeftWins (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRentable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasShells (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._getDescriptor (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.createAppliedOutfits (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isFullyElite (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.modules (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.outfits (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getCrewWithSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledForBuy (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.iconUnique (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.minRentDuration (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAmmoFull (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getShopIcon (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoLoad (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.xp (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasDisclaimer (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isInPrebattle (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isCustomStateSet (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.clearPostProgression (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.shells (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isDisabled (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.mayRestore (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRentAvailable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isCrewFull (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAlive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._parseCompDescr (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.compactDescr (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.battleAbilities (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isElite (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isSpecial (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isUnrecoverable (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOutfitLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.fuelTank (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.fullDescription (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentPackages (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.copyCrew (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getDisclaimerTag (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.crewIndices (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._sortByType (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.hasCrew (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isEquipmentLocked (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getCustomState (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.calcCrewBonuses (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.activeInNationGroup (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.modelState (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.role (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isModeHidden (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.minRentPrice (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRoleSlotActive (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.icon (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.userName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getOutfit (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.installPostProgression (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.shortUserName (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_PROPERTY** -> web.web_client_api.shop.unified_trade_in.Vehicle.rentExpiryState (Runtime property descriptor)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.getBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.Vehicle - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.Vehicle.isRotationApplied (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in - **IMPORTS** -> web.web_client_api.shop.formatters (Runtime module namespace reference)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getExpirationTime (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getTradeInPrice (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.isEnabled (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getConfig (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.ITradeInController - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInEnabled (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToSell (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.setUnifiedTradeInVehicleToBuy (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.executeUnifiedTradeIn (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getBuyVehicleFormatter (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin.getUnifiedTradeInInfo (Runtime class dictionary)
- web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin._getSellVehicleFormatter (Runtime class dictionary)