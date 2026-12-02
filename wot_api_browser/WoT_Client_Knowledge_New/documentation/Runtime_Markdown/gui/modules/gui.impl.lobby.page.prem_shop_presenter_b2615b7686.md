# gui.impl.lobby.page.prem_shop_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.prem_shop_presenter
- **Objects:** 57
- **Updated:** 2026-12-02 11:12:49

## Objects

### gui.impl.lobby.page.prem_shop_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/prem_shop_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "ILoginManager", 
    "OpenLinkEvent", 
    "PremShopPresenter", 
    "PremiumShopModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.OpenLinkEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "LOOT_BOXES_LIST", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PremShopPresenter__loginManager", 
    "_PremShopPresenter__onOpenExternalPremiumShop", 
    "_PremShopPresenter__onPremShopUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onPremShopUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getIsPremiumShop", 
    "onOpenExternalPremiumShop", 
    "setIsPremiumShop"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel"
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.getIsPremiumShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel"
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.setIsPremiumShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel"
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

## Relationships

- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePreferences (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.servers (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.fini (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.init (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.stopWgc (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getPreference (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onPremShopUpdate (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.OpenLinkEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.getIsPremiumShop (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.setIsPremiumShop (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)