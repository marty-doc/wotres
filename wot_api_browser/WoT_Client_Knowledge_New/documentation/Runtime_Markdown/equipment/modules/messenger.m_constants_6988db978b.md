# messenger.m_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.m_constants
- **Objects:** 42
- **Updated:** 2026-12-02 11:21:53

## Objects

### messenger.m_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/m_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "BATTLE_SHARED_HISTORY_MAX_LEN", 
    "BREAKERS_MAX_LENGTH", 
    "CLIENT_ACTION_ID", 
    "CLIENT_ACTION_NAMES", 
    "CLIENT_ERROR_ID", 
    "CLIENT_ERROR_NAMES", 
    "CONST_CONTAINER", 
    "GAME_ONLINE_STATUS", 
    "GUI_FORCED_CLOSE_ON_LOGIN", 
    "LAZY_CHANNEL", 
    "MESSAGES_HISTORY_MAX_LEN", 
    "MESSAGE_FLOOD_COOLDOWN", 
    "MESSENGER_COMMAND_TYPE", 
    "MESSENGER_I18N_FILE", 
    "MESSENGER_SCOPE", 
    "MESSENGER_XML_FILE", 
    "MESSENGER_XML_FILE_PATH", 
    "PRIMARY_CHANNEL_ORDER", 
    "PROTO_TYPE", 
    "PROTO_TYPE_NAMES", 
    "SCH_CLIENT_MSG_TYPE", 
    "SCH_MSGS_MAX_LENGTH", 
    "USER_ACTION_ID", 
    "USER_ACTION_ID_NAMES", 
    "USER_DEFAULT_NAME_PREFIX", 
    "USER_GUI_TYPE", 
    "USER_TAG", 
    "UserEntityScope", 
    "absolute_import", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.BATTLE_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.m_constants.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.m_constants.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.m_constants.BATTLE_SHARED_HISTORY_MAX_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

250

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.m_constants.BREAKERS_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.CLIENT_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.m_constants.CLIENT_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.m_constants.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.GAME_ONLINE_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IN_CLAN_CHAT", 
    "IN_SEARCH", 
    "ONLINE", 
    "UNDEFINED", 
    "addBit", 
    "removeBit", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.GAME_ONLINE_STATUS.addBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.GAME_ONLINE_STATUS"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.GAME_ONLINE_STATUS.removeBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.GAME_ONLINE_STATUS"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.GAME_ONLINE_STATUS.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.GAME_ONLINE_STATUS"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.LAZY_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.MESSAGES_HISTORY_MAX_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.MESSAGE_FLOOD_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.MESSENGER_COMMAND_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.MESSENGER_I18N_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

messenger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.MESSENGER_XML_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

messenger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.MESSENGER_XML_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/messenger.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.m_constants.PRIMARY_CHANNEL_ORDER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLAN", 
    "LAZY", 
    "OTHER", 
    "SYSTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.SCH_CLIENT_MSG_TYPE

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

### messenger.m_constants.SCH_MSGS_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

250

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_DEFAULT_NAME_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#settings:defaultNamePrefix

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_constants.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.UserEntityScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.m_constants.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.m_constants.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.m_constants.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.GAME_ONLINE_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.m_constants.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.m_constants.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.m_constants.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.m_constants.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.m_constants.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.m_constants.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.CLIENT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.PRIMARY_CHANNEL_ORDER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.m_constants.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.m_constants.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.m_constants.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- messenger.m_constants.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.m_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- messenger.m_constants.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.m_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- messenger.m_constants.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.m_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- messenger.m_constants.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.m_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- messenger.m_constants.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.m_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- messenger.m_constants.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.m_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- messenger.m_constants.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.m_constants.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.USER_TAG - **DECLARES_METHOD** -> messenger.m_constants.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.m_constants.USER_TAG - **DECLARES_METHOD** -> messenger.m_constants.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.m_constants.USER_TAG - **DECLARES_METHOD** -> messenger.m_constants.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.m_constants.USER_TAG - **DECLARES_METHOD** -> messenger.m_constants.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.m_constants.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_constants.USER_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)