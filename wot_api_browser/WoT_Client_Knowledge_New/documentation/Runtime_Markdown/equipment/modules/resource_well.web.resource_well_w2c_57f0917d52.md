# resource_well.web.resource_well_w2c

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.web.resource_well_w2c
- **Objects:** 39
- **Updated:** 2026-12-02 11:22:40

## Objects

### resource_well.web.resource_well_w2c

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/web/resource_well_w2c.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IResourceWellController", 
    "OpenTabWebApi", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "registerResourceWellOpenTabWebApi", 
    "showMainWindow"
  ]
}

**Additional Topics:** Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### resource_well.web.resource_well_w2c.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Resources and Configuration, Store and Purchases

### resource_well.web.resource_well_w2c.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Vehicles

### resource_well.web.resource_well_w2c.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Vehicles

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Resources and Configuration

### resource_well.web.resource_well_w2c.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Resources and Configuration

### resource_well.web.resource_well_w2c.OpenTabWebApi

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

**Additional Topics:** Resources and Configuration

### resource_well.web.resource_well_w2c.OpenTabWebApi.addTabIdCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Resources and Configuration

### resource_well.web.resource_well_w2c.OpenTabWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well.web.resource_well_w2c.OpenTabWebApi.last_stand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi"
}

**Additional Topics:** Resources and Configuration

### resource_well.web.resource_well_w2c.OpenTabWebApi.open_bundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### resource_well.web.resource_well_w2c.OpenTabWebApi.resource_well

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi"
}

**Additional Topics:** Resources and Configuration

### resource_well.web.resource_well_w2c._logger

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

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### resource_well.web.resource_well_w2c.registerResourceWellOpenTabWebApi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_well.web.resource_well_w2c.showMainWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **INHERITS** -> web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.OpenTabWebApi.last_stand (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.OpenTabWebApi.getHandlers (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.OpenTabWebApi.resource_well (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.OpenTabWebApi.open_bundle (Runtime class dictionary)
- resource_well.web.resource_well_w2c - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.web.resource_well_w2c - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.web.resource_well_w2c - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.web.resource_well_w2c.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.web.resource_well_w2c.IResourceWellController.config (Runtime property descriptor)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController - **DECLARES_METHOD** -> resource_well.web.resource_well_w2c.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)