# gui.Scaleform.daapi.view.lobby.store.browser.web_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.store.browser.web_handlers
- **Objects:** 108
- **Updated:** 2026-12-02 11:02:10

## Objects

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/web_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BattlePassWebApi", 
    "BlueprintsConvertSaleWebApi", 
    "ClansWebApi", 
    "CloseWindowWebApi", 
    "FrontLineWebApi", 
    "HangarSoundWebApi", 
    "HeroTankWebApi", 
    "LootBoxSystemWebApi", 
    "NotificationWebApi", 
    "OpenTabWebApi", 
    "OpenWindowWebApi", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "PlatformWebApi", 
    "QuestsWebApi", 
    "RankedBattlesWebApi", 
    "RequestWebApi", 
    "SeniorityAwardsWebApi", 
    "ShopWebApi", 
    "SoundStateWebApi", 
    "SoundWebApi", 
    "UILoggingWebApi", 
    "UtilWebApi", 
    "VIEW_ALIAS", 
    "_OpenTabWebApi", 
    "_SHOP_HANDLERS", 
    "absolute_import", 
    "createShopWebHandlers", 
    "showShop", 
    "webApiCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassWebApi__battlePass", 
    "_BattlePassWebApi__getTankmenScreenID", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "finishBattlePassPurchase", 
    "getHandlers", 
    "handleGetInfo", 
    "handleShowView", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.finishBattlePassPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.handleGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.handleShowView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_eventsCache", 
    "_itemsCache", 
    "_lobbyContext", 
    "doExchangeBlueprints", 
    "getBlueprintBalance", 
    "getBlueprintExchangeCategories", 
    "getBlueprintOfferByCategory", 
    "getExchangeEndTime", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.doExchangeBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getBlueprintBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getExchangeEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClansWebApi__notificationCtrl", 
    "_ClansWebApi__webCtrl", 
    "friendsStatus", 
    "getClanInfo", 
    "getHandlers", 
    "getNewsCounters", 
    "membersOnline", 
    "membersStatus", 
    "setNewsCounter", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.friendsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.getNewsCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.membersOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.membersStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.setNewsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.CloseWindowWebApi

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
    "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.CloseWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.CloseWindowWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontLineWebApi__epicController", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "getHandlers", 
    "handleGetCalendarInfo", 
    "handleGetPlayerDiscount", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi.handleGetCalendarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi.handleGetPlayerDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi._hangarSoundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi.hangarSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HeroTankWebApi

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
    "web.web_client_api.hero_tank.vehicle.HeroTankWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HeroTankWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HeroTankWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_LootBoxSystemWebApi__addBonusesInfo", 
    "_LootBoxSystemWebApi__guiLoader", 
    "_LootBoxSystemWebApi__isExistingBonus", 
    "_LootBoxSystemWebApi__itemsCache", 
    "_LootBoxSystemWebApi__lootBoxes", 
    "getHandlers", 
    "getLootBoxInfo", 
    "showBox", 
    "showInfoPage", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi._LootBoxSystemWebApi__addBonusesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsInfo, eventName, fullInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi._LootBoxSystemWebApi__isExistingBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusEntry, bonuses, fullInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.getLootBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.showBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.showInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.NotificationWebApi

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
    "web.web_client_api.ui.notification.NotificationWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.NotificationWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.NotificationWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi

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

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.addTabIdCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.last_stand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.open_bundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.resource_well

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi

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

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi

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

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PlatformWebApi__getApi", 
    "_PlatformWebApi__loginManager", 
    "_PlatformWebApi__mapping", 
    "getHandlers", 
    "getType", 
    "isConnected", 
    "isInited", 
    "isOverlayEnabled", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi._PlatformWebApi__getApi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.isOverlayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "_eventsCache", 
    "_marathonsCtrl", 
    "getHandlers", 
    "handleGetQuests", 
    "handleGetQuestsOld", 
    "handleGetStep", 
    "handleGetTokens", 
    "requestQuestDescr", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetQuestsOld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.requestQuestDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankedBattlesWebApi__eventsCache", 
    "_RankedBattlesWebApi__getRankedSeasonDossier", 
    "_RankedBattlesWebApi__itemsCache", 
    "_RankedBattlesWebApi__rankedController", 
    "closeBrowser", 
    "getGamemodeState", 
    "getHandlers", 
    "getPlatformQuestsInfo", 
    "getSeasonsStats", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonKey, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.closeBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getGamemodeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getPlatformQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getSeasonsStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi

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

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SeniorityAwardsWebApi__seniorityAwardsCtrl", 
    "getHandlers", 
    "isVehicleSelectionAvailable", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi.isVehicleSelectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi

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

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi._soundStateFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi.setSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi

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

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi._soundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi.sound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_logger", 
    "getHandlers", 
    "log", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi"
}

**Additional Topics:** Logging and Diagnostics

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi._utilFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenTabWebApi__getReturnCallback", 
    "_getVehiclePreviewReturnAlias", 
    "_getVehiclePreviewReturnCallback", 
    "_getVehicleStylePreviewCallback"
  ], 
  "bases": [
    "web.web_client_api.ui.OpenTabWebApi"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._OpenTabWebApi__getReturnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backUrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._getVehiclePreviewReturnAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi"
}

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._getVehiclePreviewReturnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._getVehicleStylePreviewCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.createShopWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **INHERITS** -> web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ShopWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SeniorityAwardsWebApi.isVehicleSelectionAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UILoggingWebApi.log (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.membersOnline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.membersStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.friendsStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.setNewsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.getNewsCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.ClansWebApi.getClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.finishBattlePassPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.handleGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.handleShowView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BattlePassWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi.sound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundWebApi._soundFini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **INHERITS** -> web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.last_stand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.resource_well (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenTabWebApi.open_bundle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.requestQuestDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetQuestsOld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.QuestsWebApi.handleGetStep (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi - **INHERITS** -> web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi - **INHERITS** -> web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.UtilWebApi._utilFini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.NotificationWebApi - **INHERITS** -> web.web_client_api.ui.notification.NotificationWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.NotificationWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.NotificationWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.SoundStateWebApi.setSoundState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getGamemodeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getPlatformQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getSeasonsStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi.closeBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.OpenTabWebApi (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._getVehiclePreviewReturnAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._getVehicleStylePreviewCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._getVehiclePreviewReturnCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers._OpenTabWebApi._OpenTabWebApi__getReturnCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.clan.ClanWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleSellWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarWindowsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.boosters.BoostersWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.manual.ManualPageWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.chat.ChatWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.squad.SquadWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.premium.PremiumViewsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.tankman.OpenTankmanWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.dialogs.DialogsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **INHERITS** -> web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.OpenWindowWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi._LootBoxSystemWebApi__addBonusesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.getLootBoxInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi._LootBoxSystemWebApi__isExistingBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.showBox (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.LootBoxSystemWebApi.showInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi.handleGetPlayerDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.FrontLineWebApi.handleGetCalendarInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HeroTankWebApi - **INHERITS** -> web.web_client_api.hero_tank.vehicle.HeroTankWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HeroTankWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HeroTankWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi - **INHERITS** -> web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.RequestWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.doExchangeBlueprints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getExchangeEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.BlueprintsConvertSaleWebApi.getBlueprintBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.isInited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi._PlatformWebApi__getApi (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PlatformWebApi.isOverlayEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.CloseWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.CloseWindowWebApi - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.browser.web_handlers.CloseWindowWebApi.getHandlers (Runtime class dictionary)