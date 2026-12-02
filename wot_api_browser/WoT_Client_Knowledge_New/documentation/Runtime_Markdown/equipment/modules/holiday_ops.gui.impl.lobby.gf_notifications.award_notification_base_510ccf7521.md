# holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base
- **Objects:** 49
- **Updated:** 2026-12-02 11:19:14

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/award_notification_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AwardNotificationBase", 
    "BLUEPRINT_NATION_ORDER", 
    "BONUSES_ORDER", 
    "CREEBOOK_NATION_ORDER", 
    "CREW_BOOK_RARITY", 
    "CREW_BOOK_TYPES", 
    "HOATMReward", 
    "HONotification", 
    "HUGE_BONUSES", 
    "MAX_ADD_REWARDS", 
    "MAX_HUGE_REWARDS", 
    "VehiclesBonus", 
    "absolute_import", 
    "bonusesSortOrder", 
    "customSplitBonuses", 
    "fromRawBonusesToBonuses", 
    "getAdvancedBonusName", 
    "getNonQuestBonuses", 
    "getSplitBonusFunction", 
    "packBonusModelAndTooltipData", 
    "splitHugeBonuses", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRewardsList", 
    "_onClick"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase._fillRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsList, bonuses, sortMethod, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HOATMReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MARKETPLACE", 
    "MARKETPLACE_TOKEN", 
    "SACK_OWNER", 
    "SACK_OWNER_TOKEN", 
    "ShortName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HOATMReward.ShortName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HOATMReward"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_HONotification__friendController", 
    "_HONotification__hangarSwitchController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowStyle", 
    "_finalize", 
    "_gfNotificationController", 
    "_hoController", 
    "_navigateToNy", 
    "_onLoading", 
    "_showStylePreview", 
    "_update", 
    "currentHangarAcceptable"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._canShowStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification"
}

**Additional Topics:** Vehicle Customization, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._showStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification"
}

**Additional Topics:** User Interface, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification.currentHangarAcceptable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.MAX_ADD_REWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.MAX_HUGE_REWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.bonusesSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.customSplitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.fromRawBonusesToBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawBonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.getAdvancedBonusName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.getSplitBonusFunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.splitHugeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HONotification._canShowStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HOATMReward - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HOATMReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.HOATMReward.ShortName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.formattedList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.formatValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentCycle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentWins (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentSeason (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.compensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentDays (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentBattles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getRentInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)