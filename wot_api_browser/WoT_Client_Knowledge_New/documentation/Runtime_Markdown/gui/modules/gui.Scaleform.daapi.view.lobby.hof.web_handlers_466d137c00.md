# gui.Scaleform.daapi.view.lobby.hof.web_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hof.web_handlers
- **Objects:** 38
- **Updated:** 2026-12-02 11:01:32

## Objects

### gui.Scaleform.daapi.view.lobby.hof.web_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hof/web_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CloseBrowserViewWebApiMixin", 
    "ContextMenuWebApi", 
    "OpenTabWebApi", 
    "OpenWindowWebApi", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "RequestWebApi", 
    "ShopWebApi", 
    "SoundWebApi", 
    "VehiclesWebApi", 
    "absolute_import", 
    "createHofWebHandlers", 
    "w2capi", 
    "webApiCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.CloseBrowserViewWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "browser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.CloseBrowserViewWebApiMixin.browser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.CloseBrowserViewWebApiMixin"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.ContextMenuWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.menu.UserMenuWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.ContextMenuWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.ContextMenuWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addTabIdCallback", 
    "getHandlers", 
    "last_stand", 
    "open_bundle", 
    "resource_well", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.hangar.HangarTabWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin", 
    "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin", 
    "web.web_client_api.ui.missions.MissionsWebApiMixin", 
    "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
    "web.web_client_api.ui.shop.ShopWebApiMixin", 
    "web.web_client_api.ui.storage.StorageWebApiMixin", 
    "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
    "web.web_client_api.ui.missions.PersonalMissionsWebApiMixin", 
    "web.web_client_api.ui.badges.BadgesWebApiMixin", 
    "web.web_client_api.ui.frontline.OpenFrontLinePagesMixin", 
    "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
    "web.web_client_api.ui.maps_training.OpenMapsTrainingMixin", 
    "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
    "web.web_client_api.battle_pass.BattlePassWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.addTabIdCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.last_stand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.open_bundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.resource_well

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin", 
    "web.web_client_api.ui.clan.ClanWindowWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileWindowWebApiMixin", 
    "web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleSellWebApiMixin", 
    "web.web_client_api.ui.hangar.HangarWindowsWebApiMixin", 
    "web.web_client_api.ui.boosters.BoostersWindowWebApiMixin", 
    "web.web_client_api.ui.manual.ManualPageWebApiMixin", 
    "web.web_client_api.ui.chat.ChatWebApiMixin", 
    "web.web_client_api.ui.squad.SquadWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin", 
    "web.web_client_api.ui.premium.PremiumViewsWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin", 
    "web.web_client_api.ui.tankman.OpenTankmanWebApiMixin", 
    "web.web_client_api.ui.dialogs.DialogsWebApiMixin", 
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin", 
    "web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.shop.actions.ActionsWebApiMixin", 
    "web.web_client_api.shop.stats.BalanceWebApiMixin", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin", 
    "web.web_client_api.shop.trade.TradeWebApiMixin", 
    "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
    "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin", 
    "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin", 
    "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
    "web.web_client_api.shop.common.SettingsWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ENTER_EXIT_SOUND_MAPPING", 
    "_soundFini", 
    "getHandlers", 
    "sound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi._soundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi.sound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehiclesWebApi__getAvgDamageShells", 
    "_VehiclesWebApi__getPiercingPowerShells", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "dismountVehicleEnhancement", 
    "getHandlers", 
    "itemsCache", 
    "setVehicleEnhancement", 
    "vehicleInfo", 
    "vehicleParams", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.dismountVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.setVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.vehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.vehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi"
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.createHofWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.web_handlers.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.ShopWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.clan.ClanWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleSellWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarWindowsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.boosters.BoostersWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.manual.ManualPageWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.chat.ChatWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.squad.SquadWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.premium.PremiumViewsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.tankman.OpenTankmanWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.dialogs.DialogsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenWindowWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.dismountVehicleEnhancement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.vehicleParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.setVehicleEnhancement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.VehiclesWebApi.vehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi.sound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.SoundWebApi._soundFini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.last_stand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.resource_well (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.OpenTabWebApi.open_bundle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.RequestWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.CloseBrowserViewWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.CloseBrowserViewWebApiMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.CloseBrowserViewWebApiMixin.browser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ContextMenuWebApi - **INHERITS** -> web.web_client_api.ui.menu.UserMenuWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.web_handlers.ContextMenuWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.web_handlers.ContextMenuWebApi.getHandlers (Runtime class dictionary)