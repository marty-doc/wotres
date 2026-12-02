# open_bundle.web.w2c_api

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.web.w2c_api
- **Objects:** 26
- **Updated:** 2026-12-02 11:22:24

## Objects

### open_bundle.web.w2c_api

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/web/w2c_api.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IOpenBundleController", 
    "OpenTabWebApi", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "registerOpenBundleWebApi", 
    "showOpenBundleMainView"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Store and Purchases

### open_bundle.web.w2c_api.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Store and Purchases

### open_bundle.web.w2c_api.OpenTabWebApi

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

**Additional Topics:** Store and Purchases

### open_bundle.web.w2c_api.OpenTabWebApi.addTabIdCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases

### open_bundle.web.w2c_api.OpenTabWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### open_bundle.web.w2c_api.OpenTabWebApi.last_stand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

**Additional Topics:** Store and Purchases

### open_bundle.web.w2c_api.OpenTabWebApi.open_bundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

**Additional Topics:** Store and Purchases

### open_bundle.web.w2c_api.OpenTabWebApi.resource_well

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### open_bundle.web.w2c_api._logger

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

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### open_bundle.web.w2c_api.registerOpenBundleWebApi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### open_bundle.web.w2c_api.showOpenBundleMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **INHERITS** -> web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi - **DECLARES_METHOD** -> open_bundle.web.w2c_api.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi - **DECLARES_METHOD** -> open_bundle.web.w2c_api.OpenTabWebApi.last_stand (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi - **DECLARES_METHOD** -> open_bundle.web.w2c_api.OpenTabWebApi.getHandlers (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi - **DECLARES_METHOD** -> open_bundle.web.w2c_api.OpenTabWebApi.resource_well (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi - **DECLARES_METHOD** -> open_bundle.web.w2c_api.OpenTabWebApi.open_bundle (Runtime class dictionary)
- open_bundle.web.w2c_api - **IMPORTS** -> logging (Runtime module namespace reference)
- open_bundle.web.w2c_api - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.web.w2c_api - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.web.w2c_api.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.web.w2c_api.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.web.w2c_api.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.web.w2c_api.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.web.w2c_api.IOpenBundleController.getBundle (Runtime class dictionary)