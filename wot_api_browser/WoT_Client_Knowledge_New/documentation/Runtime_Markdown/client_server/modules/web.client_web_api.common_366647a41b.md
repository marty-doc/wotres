# web.client_web_api.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.common
- **Objects:** 67
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.client_web_api.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BalanceEventHandler", 
    "BattlePassEventHandler", 
    "BrowsersBridgeC2W", 
    "Event", 
    "PersonalExchangeRatesDiscountsEventHandler", 
    "PlatformEventHandler", 
    "RankedEventHandler", 
    "ReactiveCommunicationEventHandler", 
    "SeniorityAwardsEventHandler", 
    "TelecomTokenEventHandler", 
    "UnifiedTradeInEventHandler", 
    "VehicleCompareEventHandler", 
    "VehicleStateEventHandler", 
    "WebEventSender", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.common.BalanceEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BalanceEventHandler__itemsCache", 
    "_BalanceEventHandler__onBalanceUpdate", 
    "_BalanceEventHandler__onWalletUpdate", 
    "_BalanceEventHandler__walletController", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onWalletUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.BalanceEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.BalanceEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.BattlePassEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattlePassEventHandler__battlePass", 
    "_BattlePassEventHandler__sendInfo", 
    "_getEvents", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.common.BattlePassEventHandler._BattlePassEventHandler__sendInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.common.BattlePassEventHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.common.BattlePassEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.common.BattlePassEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.common.BrowsersBridgeC2W

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BrowsersBridgeC2W__handleProxyData", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.common.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BrowsersBridgeC2W"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.common.BrowsersBridgeC2W.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BrowsersBridgeC2W"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.common.BrowsersBridgeC2W.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.BrowsersBridgeC2W"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.common.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.common.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PersonalExchangeRatesDiscountsEventHandler__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsEventHandler__sendNotify", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler"
}

**Additional Topics:** Events and Handlers

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.PlatformEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PlatformEventHandler__onOverlay", 
    "_PlatformEventHandler__onPayment", 
    "_PlatformEventHandler__platform", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onPayment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.common.PlatformEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.common.PlatformEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.PlatformEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### web.client_web_api.common.RankedEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RankedEventHandler__onTokensUpdate", 
    "_RankedEventHandler__sendTokens", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Equipment and Consumables

### web.client_web_api.common.RankedEventHandler._RankedEventHandler__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Equipment and Consumables

### web.client_web_api.common.RankedEventHandler._RankedEventHandler__sendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Equipment and Consumables

### web.client_web_api.common.RankedEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Equipment and Consumables

### web.client_web_api.common.RankedEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.RankedEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Equipment and Consumables

### web.client_web_api.common.ReactiveCommunicationEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ReactiveCommunicationEventHandler__onChannelMessage", 
    "_ReactiveCommunicationEventHandler__onSubscriptionClosed", 
    "_ReactiveCommunicationEventHandler__service", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.common.ReactiveCommunicationEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.common.ReactiveCommunicationEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.common.ReactiveCommunicationEventHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.common.ReactiveCommunicationEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### web.client_web_api.common.SeniorityAwardsEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SeniorityAwardsEventHandler__seniorityAwardsCtrl", 
    "_SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.SeniorityAwardsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.SeniorityAwardsEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.SeniorityAwardsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.SeniorityAwardsEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.SeniorityAwardsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.TelecomTokenEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TelecomTokenEventHandler__onServerSettingChanged", 
    "_TelecomTokenEventHandler__onTokensUpdate", 
    "_TelecomTokenEventHandler__sendNotify", 
    "_lobbyContext", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__sendNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler"
}

**Additional Topics:** Events and Handlers

### web.client_web_api.common.TelecomTokenEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.TelecomTokenEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.TelecomTokenEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.UnifiedTradeInEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_UnifiedTradeInEventHandler__onTokensUpdate", 
    "_UnifiedTradeInEventHandler__onTradeInDataChanged", 
    "_UnifiedTradeInEventHandler__tradeIn", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTradeInDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.UnifiedTradeInEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.UnifiedTradeInEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.UnifiedTradeInEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.VehicleCompareEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleCompareEventHandler__comparisonBasket", 
    "_VehicleCompareEventHandler__onComparisonBasketChange", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.VehicleCompareEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleCompareEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.VehicleCompareEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleCompareEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.VehicleCompareEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleStateEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleStateEventHandler__itemsCache", 
    "_VehicleStateEventHandler__onVehicleStateChanged", 
    "_VehicleStateEventHandler__sendVehicleState", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleStateEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.VehicleStateEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.VehicleStateEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.common.WebEventSender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createHandlers", 
    "fini", 
    "init", 
    "sendEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.common.WebEventSender._createHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.WebEventSender"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.common.WebEventSender.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.WebEventSender"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.common.WebEventSender.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.WebEventSender"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.common.WebEventSender.sendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.common.WebEventSender"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.common._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- web.client_web_api.common.PlatformEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.PlatformEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onOverlay (Runtime class dictionary)
- web.client_web_api.common.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.PlatformEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.PlatformEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.PlatformEventHandler._PlatformEventHandler__onPayment (Runtime class dictionary)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.BattlePassEventHandler - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- web.client_web_api.common.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BattlePassEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BattlePassEventHandler._getEvents (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BattlePassEventHandler._BattlePassEventHandler__sendInfo (Runtime class dictionary)
- web.client_web_api.common.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BattlePassEventHandler.init (Runtime class dictionary)
- web.client_web_api.common - **IMPORTS** -> logging (Runtime module namespace reference)
- web.client_web_api.common.SeniorityAwardsEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.SeniorityAwardsEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.SeniorityAwardsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.SeniorityAwardsEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.SeniorityAwardsEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.SeniorityAwardsEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated (Runtime class dictionary)
- web.client_web_api.common.VehicleCompareEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.VehicleCompareEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.VehicleCompareEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.VehicleCompareEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.VehicleCompareEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.VehicleCompareEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.RankedEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.RankedEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.RankedEventHandler._RankedEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.common.RankedEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.RankedEventHandler._RankedEventHandler__sendTokens (Runtime class dictionary)
- web.client_web_api.common.WebEventSender - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.common.WebEventSender - **DECLARES_METHOD** -> web.client_web_api.common.WebEventSender.fini (Runtime class dictionary)
- web.client_web_api.common.WebEventSender - **DECLARES_METHOD** -> web.client_web_api.common.WebEventSender.sendEvent (Runtime class dictionary)
- web.client_web_api.common.WebEventSender - **DECLARES_METHOD** -> web.client_web_api.common.WebEventSender.init (Runtime class dictionary)
- web.client_web_api.common.WebEventSender - **DECLARES_METHOD** -> web.client_web_api.common.WebEventSender._createHandlers (Runtime class dictionary)
- web.client_web_api.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.client_web_api.common.ReactiveCommunicationEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.ReactiveCommunicationEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.ReactiveCommunicationEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.ReactiveCommunicationEventHandler - **DECLARES_PROPERTY** -> web.client_web_api.common.ReactiveCommunicationEventHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.common.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onSubscriptionClosed (Runtime class dictionary)
- web.client_web_api.common.ReactiveCommunicationEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.ReactiveCommunicationEventHandler._ReactiveCommunicationEventHandler__onChannelMessage (Runtime class dictionary)
- web.client_web_api.common.BrowsersBridgeC2W - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.BrowsersBridgeC2W - **DECLARES_METHOD** -> web.client_web_api.common.BrowsersBridgeC2W.fini (Runtime class dictionary)
- web.client_web_api.common.BrowsersBridgeC2W - **DECLARES_METHOD** -> web.client_web_api.common.BrowsersBridgeC2W.init (Runtime class dictionary)
- web.client_web_api.common.BrowsersBridgeC2W - **DECLARES_METHOD** -> web.client_web_api.common.BrowsersBridgeC2W._BrowsersBridgeC2W__handleProxyData (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.UnifiedTradeInEventHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- web.client_web_api.common.UnifiedTradeInEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.UnifiedTradeInEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.UnifiedTradeInEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTradeInDataChanged (Runtime class dictionary)
- web.client_web_api.common.UnifiedTradeInEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.UnifiedTradeInEventHandler._UnifiedTradeInEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.VehicleStateEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState (Runtime class dictionary)
- web.client_web_api.common.VehicleStateEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.VehicleStateEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.TelecomTokenEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.TelecomTokenEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.TelecomTokenEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__sendNotify (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onTokensUpdate (Runtime class dictionary)
- web.client_web_api.common.TelecomTokenEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.TelecomTokenEventHandler._TelecomTokenEventHandler__onServerSettingChanged (Runtime class dictionary)
- web.client_web_api.common.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- web.client_web_api.common.Event - **DECLARES_METHOD** -> web.client_web_api.common.Event.clear (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.common.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BalanceEventHandler.fini (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BalanceEventHandler.init (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onWalletUpdate (Runtime class dictionary)
- web.client_web_api.common.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.common.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate (Runtime class dictionary)