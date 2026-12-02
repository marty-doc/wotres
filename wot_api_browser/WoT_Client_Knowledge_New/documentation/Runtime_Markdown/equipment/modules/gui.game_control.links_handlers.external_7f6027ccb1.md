# gui.game_control.links_handlers.external

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.links_handlers.external
- **Objects:** 68
- **Updated:** 2026-12-02 11:05:22

## Objects

### gui.game_control.links_handlers.external

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/links_handlers/external.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AddPlatformTagLinksHandler", 
    "AddPlatformTagLinksToArgsUrlHandler", 
    "BigWorld", 
    "CheckHandleResult", 
    "DISTRIBUTION_PLATFORM", 
    "ILinksHandler", 
    "ILoginManager", 
    "LOG_CURRENT_EXCEPTION", 
    "OpenBrowserHandler", 
    "PremShopLinksForArgsUrlHandler", 
    "PremShopLinksHandler", 
    "_INGAME_SHOP_PARAM", 
    "_PATH_TO_CHECK_ARGS", 
    "_PLATFORM_PARAM", 
    "_URL_ARGS_TO_CHECK", 
    "_WOT_PLATFORM_PARAM", 
    "_getUrlsMapFromLinkArgs", 
    "_logger", 
    "absolute_import", 
    "addParamsToUrlQuery", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "parse_qs", 
    "shop_helpers", 
    "showShop", 
    "typing", 
    "urlparse", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_AddPlatformTagLinksHandler__loginManager", 
    "_addPlatformParamToUrl", 
    "_getPlatform", 
    "_hasWotPlatformTags", 
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.OpenBrowserHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._addPlatformParamToUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._getPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._hasWotPlatformTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.checkHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_hasWotPlatformTags", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.AddPlatformTagLinksHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler._hasWotPlatformTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.CheckHandleResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CheckHandleResult(handled, externalAllowed)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "externalAllowed", 
    "handled"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.CheckHandleResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.CheckHandleResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CheckHandleResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.CheckHandleResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CheckHandleResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.CheckHandleResult.externalAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.CheckHandleResult.handled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.CheckHandleResult"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CHINA_360", 
    "EPIC", 
    "STEAM", 
    "WG", 
    "WIN_STORE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external.ILinksHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILinksHandler.checkHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILinksHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager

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

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface, Networking and Protocols, Social Features and Communication

### gui.game_control.links_handlers.external.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.links_handlers.external.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.game_control.links_handlers.external.OpenBrowserHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.ILinksHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.OpenBrowserHandler.checkHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.OpenBrowserHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.OpenBrowserHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.OpenBrowserHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.PremShopLinksHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.checkHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external.PremShopLinksHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_PremShopLinksHandler__getIngameShopArgs", 
    "checkHandle", 
    "handle"
  ], 
  "bases": [
    "gui.game_control.links_handlers.external.ILinksHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external.PremShopLinksHandler._PremShopLinksHandler__getIngameShopArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Graphics and Rendering, Store and Purchases

### gui.game_control.links_handlers.external.PremShopLinksHandler.checkHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external.PremShopLinksHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.PremShopLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external._INGAME_SHOP_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ingame_shop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external._PATH_TO_CHECK_ARGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

/id/signin/token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.game_control.links_handlers.external._PLATFORM_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

platform

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external._WOT_PLATFORM_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wot_platform

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.external._getUrlsMapFromLinkArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.game_control.links_handlers.external.addParamsToUrlQuery

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.game_control.links_handlers.external.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.external.defaultdict"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.parse_qs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.game_control.links_handlers.external.urlparse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.external.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.game_control.links_handlers.external.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

## Relationships

- gui.game_control.links_handlers.external.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.links_handlers.external.defaultdict - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.defaultdict.copy (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.writePreferences (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.links_handlers.external.ILoginManager.servers (Runtime property descriptor)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.fini (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.links_handlers.external.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.links_handlers.external.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.init (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.stopWgc (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.getPreference (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILoginManager - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler - **INHERITS** -> gui.game_control.links_handlers.external.PremShopLinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.PremShopLinksForArgsUrlHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler - **INHERITS** -> gui.game_control.links_handlers.external.AddPlatformTagLinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler._hasWotPlatformTags (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.AddPlatformTagLinksToArgsUrlHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.CheckHandleResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.links_handlers.external.CheckHandleResult - **DECLARES_PROPERTY** -> gui.game_control.links_handlers.external.CheckHandleResult.externalAllowed (Runtime property descriptor)
- gui.game_control.links_handlers.external.CheckHandleResult - **DECLARES_PROPERTY** -> gui.game_control.links_handlers.external.CheckHandleResult.handled (Runtime property descriptor)
- gui.game_control.links_handlers.external.CheckHandleResult - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.CheckHandleResult._make (Runtime class dictionary)
- gui.game_control.links_handlers.external.CheckHandleResult - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.CheckHandleResult._replace (Runtime class dictionary)
- gui.game_control.links_handlers.external.CheckHandleResult - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.CheckHandleResult._asdict (Runtime class dictionary)
- gui.game_control.links_handlers.external - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.links_handlers.external.PremShopLinksHandler - **INHERITS** -> gui.game_control.links_handlers.external.ILinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.PremShopLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.PremShopLinksHandler._PremShopLinksHandler__getIngameShopArgs (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.PremShopLinksHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.PremShopLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.PremShopLinksHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler - **INHERITS** -> gui.game_control.links_handlers.external.OpenBrowserHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._hasWotPlatformTags (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.AddPlatformTagLinksHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._getPlatform (Runtime class dictionary)
- gui.game_control.links_handlers.external.AddPlatformTagLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.AddPlatformTagLinksHandler._addPlatformParamToUrl (Runtime class dictionary)
- gui.game_control.links_handlers.external - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.links_handlers.external - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.store.browser.shop_helpers (Runtime module namespace reference)
- gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.DISTRIBUTION_PLATFORM._member_type_ (Runtime class dictionary)
- gui.game_control.links_handlers.external - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.links_handlers.external - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.links_handlers.external.OpenBrowserHandler - **INHERITS** -> gui.game_control.links_handlers.external.ILinksHandler (Runtime class __bases__)
- gui.game_control.links_handlers.external.OpenBrowserHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.OpenBrowserHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.OpenBrowserHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.OpenBrowserHandler.handle (Runtime class dictionary)
- gui.game_control.links_handlers.external - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.links_handlers.external.ILinksHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.external.ILinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILinksHandler.checkHandle (Runtime class dictionary)
- gui.game_control.links_handlers.external.ILinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.external.ILinksHandler.handle (Runtime class dictionary)