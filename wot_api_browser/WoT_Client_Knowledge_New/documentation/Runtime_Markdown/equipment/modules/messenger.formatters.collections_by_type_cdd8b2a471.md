# messenger.formatters.collections_by_type

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters.collections_by_type
- **Objects:** 9
- **Updated:** 2026-12-02 11:21:45

## Objects

### messenger.formatters.collections_by_type

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/collections_by_type.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "GiftSystemMessagesProxy", 
    "SCH_CLIENT_MSG_TYPE", 
    "_HANGAR_QUESTS_SUB_FORMATTERS", 
    "_PERSONAL_MISSIONS_SUB_FORMATTERS", 
    "_SM_TYPE", 
    "_prFormatters", 
    "_sc", 
    "_wotPlusFormatters", 
    "absolute_import", 
    "auto_boxes_subformatters", 
    "initRegistrationFormatters", 
    "personal_missions_formatters", 
    "registerLootBoxAutoOpenSubFormatters", 
    "registerMessengerClientFormatter", 
    "registerMessengerServerFormatter", 
    "registerTokenQuestsSubFormatters", 
    "token_quest_subformatters"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.collections_by_type.GiftSystemMessagesProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GiftSystemMessagesProxy__giftSystemCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.collections_by_type.GiftSystemMessagesProxy.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.collections_by_type.GiftSystemMessagesProxy"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.collections_by_type.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.collections_by_type.initRegistrationFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.collections_by_type.registerLootBoxAutoOpenSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.collections_by_type.registerMessengerClientFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType, formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.collections_by_type.registerMessengerServerFormatter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.collections_by_type.registerTokenQuestsSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

## Relationships

- messenger.formatters.collections_by_type - **IMPORTS** -> messenger.formatters.service_channel (Runtime module namespace reference)
- messenger.formatters.collections_by_type - **IMPORTS** -> messenger.formatters.personal_reserves (Runtime module namespace reference)
- messenger.formatters.collections_by_type - **IMPORTS** -> messenger.formatters.wot_plus (Runtime module namespace reference)
- messenger.formatters.collections_by_type.GiftSystemMessagesProxy - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.collections_by_type.GiftSystemMessagesProxy - **DECLARES_METHOD** -> messenger.formatters.collections_by_type.GiftSystemMessagesProxy.format (Runtime class dictionary)
- messenger.formatters.collections_by_type.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.collections_by_type - **IMPORTS** -> messenger.formatters.personal_missions_formatters (Runtime module namespace reference)
- messenger.formatters.collections_by_type - **IMPORTS** -> messenger.formatters.auto_boxes_subformatters (Runtime module namespace reference)
- messenger.formatters.collections_by_type - **IMPORTS** -> messenger.formatters.token_quest_subformatters (Runtime module namespace reference)