# OneTimeGiftPersonality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/OneTimeGiftPersonality
- **Objects:** 53
- **Updated:** 2026-12-02 10:57:00

## Objects

### OneTimeGiftPersonality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/OneTimeGiftPersonality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "LOG_DEBUG", 
    "ONE_TIME_GIFT_TOOLTIP_SET", 
    "OTGSeniorityRewardAwardView", 
    "OTGSeniorityRewardVehiclesView", 
    "OneTimeGiftAdditionalRewardsReceiveFormatter", 
    "OneTimeGiftCollectorRewardsReceiveFormatter", 
    "OneTimeGiftVehiclesReceiveFormatter", 
    "OneTimeGiftWDRCompensationReceiveFormatter", 
    "absolute_import", 
    "fini", 
    "gui_constants", 
    "init", 
    "preInit", 
    "registerLobbyTooltipsBuilders", 
    "registerMessengerClientFormatter", 
    "registerMessengerClientFormatters", 
    "registerOTGNotificationsListeners", 
    "registerOneTimeGiftController", 
    "registerScaleformLobbyPackages", 
    "registerSeniorityAwardViewClass", 
    "registerSeniorityAwardsExtraRewards", 
    "registerSeniorityVehicleViewClass", 
    "registerWDRSeniorityAwardsEventBanner", 
    "start", 
    "tryEnterOneTimeGift"
  ]
}

### OneTimeGiftPersonality.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_OTGSeniorityRewardAwardView__otgCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getExtraBonuses", 
    "_getIsOtgRewardsAvailable", 
    "_needBlockShopTransition", 
    "_onLoading", 
    "_onSettingsChange"
  ], 
  "bases": [
    "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
    "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getExtraBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getIsOtgRewardsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView"
}

**Additional Topics:** User Interface, Progression and Economy

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._needBlockShopTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView"
}

**Additional Topics:** User Interface, Progression and Economy

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_OTGSeniorityRewardVehiclesView__otgCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getIsOtgRewardsAvailable", 
    "_onSettingsChange"
  ], 
  "bases": [
    "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
    "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getIsOtgRewardsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BULLET", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__CURRENCY_ORDER", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__itemsCache", 
    "_TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** XML and Game Configuration, Progression and Economy, Resources and Configuration

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Crew and Skills, Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (currencyName, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy, Vehicles

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_OneTimeGiftCollectorRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** XML and Game Configuration, Progression and Economy, Resources and Configuration

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter"
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OneTimeGiftVehiclesReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftVehiclesReceiveFormatter__BULLET", 
    "_OneTimeGiftVehiclesReceiveFormatter__INDENT", 
    "_OneTimeGiftVehiclesReceiveFormatter__SEPARATOR", 
    "_OneTimeGiftVehiclesReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftVehiclesReceiveFormatter__formatVehicles", 
    "_OneTimeGiftVehiclesReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Vehicles

### OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter"
}

**Additional Topics:** Vehicles

### OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter"
}

**Additional Topics:** Vehicles

### OneTimeGiftPersonality.OneTimeGiftWDRCompensationReceiveFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_TEMPLATE"
  ], 
  "bases": [
    "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
  ]
}

### OneTimeGiftPersonality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### OneTimeGiftPersonality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### OneTimeGiftPersonality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### OneTimeGiftPersonality.registerLobbyTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### OneTimeGiftPersonality.registerMessengerClientFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType, formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### OneTimeGiftPersonality.registerMessengerClientFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### OneTimeGiftPersonality.registerOTGNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### OneTimeGiftPersonality.registerOneTimeGiftController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### OneTimeGiftPersonality.registerScaleformLobbyPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration

### OneTimeGiftPersonality.registerSeniorityAwardViewClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### OneTimeGiftPersonality.registerSeniorityAwardsExtraRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### OneTimeGiftPersonality.registerSeniorityVehicleViewClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### OneTimeGiftPersonality.registerWDRSeniorityAwardsEventBanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### OneTimeGiftPersonality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### OneTimeGiftPersonality.tryEnterOneTimeGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- OneTimeGiftPersonality.OneTimeGiftWDRCompensationReceiveFormatter - **INHERITS** -> one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter (Runtime class __bases__)
- OneTimeGiftPersonality - **IMPORTS** -> one_time_gift.gui.gui_constants (Runtime module namespace reference)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter.format (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter.format (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter.format (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter - **DECLARES_METHOD** -> OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView - **INHERITS** -> one_time_gift.gui.shared.lock_overlays.NotificationsLockedView (Runtime class __bases__)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView - **INHERITS** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView (Runtime class __bases__)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getEvents (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._onSettingsChange (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getIsOtgRewardsAvailable (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **INHERITS** -> one_time_gift.gui.shared.lock_overlays.NotificationsLockedView (Runtime class __bases__)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **INHERITS** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView (Runtime class __bases__)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onLoading (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getExtraBonuses (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onSettingsChange (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getIsOtgRewardsAvailable (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **DECLARES_METHOD** -> OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getEvents (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView - **DECLARES_PROPERTY** -> OneTimeGiftPersonality.OTGSeniorityRewardAwardView._needBlockShopTransition (Runtime property descriptor)