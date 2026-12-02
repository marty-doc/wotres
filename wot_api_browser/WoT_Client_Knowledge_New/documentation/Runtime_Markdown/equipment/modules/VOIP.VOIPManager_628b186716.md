# VOIP.VOIPManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VOIP.VOIPManager
- **Objects:** 207
- **Updated:** 2026-12-02 10:57:08

## Objects

### VOIP.VOIPManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VOIP/VOIPManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BigWorld", 
    "CLIENT_INACTIVITY_TIMEOUT", 
    "Event", 
    "ISettingsCore", 
    "MessengerStorageDescriptor", 
    "MutedFindCriteria", 
    "PROTO_TYPE", 
    "SOUND", 
    "STATE", 
    "Settings", 
    "SoundGroups", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "UsersStorage", 
    "VOIPCommon", 
    "VOIPFsm", 
    "VOIPHandler", 
    "VOIPManager", 
    "VOIP_CREDS_MODE_CHANNEL_REFRESH", 
    "VOIP_SUPPORTED_API", 
    "_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_BACK_OFF_MAX_DELAY", 
    "_BACK_OFF_MIN_DELAY", 
    "_BACK_OFF_MODIFIER", 
    "_LOG_DIGITS", 
    "_LOG_REPEAT_BURST", 
    "_LOG_REPEAT_KEYS_MAX", 
    "_LOG_REPEAT_WINDOW", 
    "_logger", 
    "absolute_import", 
    "backoff", 
    "dependency", 
    "g_messengerEvents", 
    "getPlayerDatabaseID", 
    "logging", 
    "proto_getter", 
    "range", 
    "re", 
    "round_py2_style_int", 
    "viewitems"
  ]
}

### VOIP.VOIPManager.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### VOIP.VOIPManager.CLIENT_INACTIVITY_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling

### VOIP.VOIPManager.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### VOIP.VOIPManager.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### VOIP.VOIPManager.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### VOIP.VOIPManager.MutedFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### VOIP.VOIPManager.PROTO_TYPE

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

### VOIP.VOIPManager.SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio

### VOIP.VOIPManager.STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "JOINED_CHANNEL", 
    "JOINING_CHANNEL", 
    "LEAVING_CHANNEL", 
    "LOGGED_IN", 
    "LOGGING_IN", 
    "LOGGING_OUT", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.USER_ACTION_ID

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

### VOIP.VOIPManager.USER_TAG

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

### VOIP.VOIPManager.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### VOIP.VOIPManager.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### VOIP.VOIPManager.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.USER_TAG"
}

### VOIP.VOIPManager.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.USER_TAG"
}

### VOIP.VOIPManager.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### VOIP.VOIPManager.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

**Additional Topics:** Client-Server Communication

### VOIP.VOIPManager.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

**Additional Topics:** Client-Server Communication

### VOIP.VOIPManager.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### VOIP.VOIPManager.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### VOIP.VOIPManager.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### VOIP.VOIPManager.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.UsersStorage"
}

### VOIP.VOIPManager.VOIPFsm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VOIPFsm__setState", 
    "getState", 
    "inNoneState", 
    "reset", 
    "start", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.VOIPFsm._VOIPFsm__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPFsm"
}

### VOIP.VOIPManager.VOIPFsm.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPFsm"
}

### VOIP.VOIPManager.VOIPFsm.inNoneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPFsm"
}

### VOIP.VOIPManager.VOIPFsm.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPFsm"
}

### VOIP.VOIPManager.VOIPFsm.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPFsm"
}

### VOIP.VOIPManager.VOIPFsm.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, voip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPFsm"
}

### VOIP.VOIPManager.VOIPHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "onCaptureDevicesArrived", 
    "onLog", 
    "onLoginStateChange", 
    "onMuteLocalMic", 
    "onNetworkTest", 
    "onParticipantAdded", 
    "onParticipantRemoved", 
    "onParticipantUpdated", 
    "onSessionAdded", 
    "onSessionRemoved", 
    "onSetCaptureDevice", 
    "onSetLocalMicVolume", 
    "onSetLocalSpeakerVolume", 
    "onVoipDestroyed", 
    "onVoipInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onCaptureDevicesArrived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onLoginStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onMuteLocalMic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onNetworkTest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### VOIP.VOIPManager.VOIPHandler.onParticipantAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onParticipantRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onParticipantUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onSessionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onSessionRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onSetCaptureDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onSetLocalMicVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onSetLocalSpeakerVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onVoipDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Damage and Destruction, Events and Handlers

### VOIP.VOIPManager.VOIPHandler.onVoipInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPManager.VOIPManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 100, 
  "attribute_names": [
    "_VOIPManager__armChannelTokenTimeout", 
    "_VOIPManager__cancelChannelTokenTimeout", 
    "_VOIPManager__cancelReloginCallback", 
    "_VOIPManager__clearDesiredChannel", 
    "_VOIPManager__clearUser", 
    "_VOIPManager__disable", 
    "_VOIPManager__dropPendingRelogin", 
    "_VOIPManager__enable", 
    "_VOIPManager__evaluateAutoJoinChannel", 
    "_VOIPManager__extractDBIDFromURI", 
    "_VOIPManager__getPlayerName", 
    "_VOIPManager__isAnyoneTalking", 
    "_VOIPManager__isAutoJoinChannel", 
    "_VOIPManager__joinChannel", 
    "_VOIPManager__leaveChannel", 
    "_VOIPManager__login", 
    "_VOIPManager__loginUser", 
    "_VOIPManager__loginUserOnCallback", 
    "_VOIPManager__me_onChannelAvailable", 
    "_VOIPManager__me_onChannelLost", 
    "_VOIPManager__me_onCredentialFailed", 
    "_VOIPManager__me_onCredentialReceived", 
    "_VOIPManager__me_onUserActionReceived", 
    "_VOIPManager__me_onUsersListReceived", 
    "_VOIPManager__muffleMasterVolume", 
    "_VOIPManager__muteParticipantForMe", 
    "_VOIPManager__onChannelTokenTimeout", 
    "_VOIPManager__onChatActionMute", 
    "_VOIPManager__onStateChanged", 
    "_VOIPManager__reloginUser", 
    "_VOIPManager__requestChannelToken", 
    "_VOIPManager__requestCredentials", 
    "_VOIPManager__resetToInitializedState", 
    "_VOIPManager__restoreMasterVolume", 
    "_VOIPManager__sendLeaveChannelCommand", 
    "_VOIPManager__setAvailableChannel", 
    "_VOIPManager__setMicMute", 
    "_VOIPManager__setReloginCallback", 
    "_VOIPManager__setVolume", 
    "_VOIPManager__takeWarningSlot", 
    "applyChannelSetting", 
    "bwProto", 
    "destroy", 
    "enable", 
    "enableCurrentChannel", 
    "enterTestChannel", 
    "finalise", 
    "getAPI", 
    "getCaptureDevices", 
    "getCaptureDevicesNames", 
    "getCurrentCaptureDevice", 
    "getCurrentChannel", 
    "getState", 
    "getUser", 
    "getVOIPDomain", 
    "hasDesiredChannel", 
    "initialize", 
    "isChannelAvailable", 
    "isCurrentChannelEnabled", 
    "isEnabled", 
    "isInDesiredChannel", 
    "isInTesting", 
    "isInitialized", 
    "isInitializing", 
    "isLiveKit", 
    "isLoggedIn", 
    "isNotInitialized", 
    "isParticipantTalking", 
    "isVoiceSupported", 
    "leaveTestChannel", 
    "logout", 
    "onCaptureDevicesArrived", 
    "onConnected", 
    "onDisconnected", 
    "onLog", 
    "onLoginStateChange", 
    "onMuteLocalMic", 
    "onNetworkTest", 
    "onParticipantAdded", 
    "onParticipantRemoved", 
    "onParticipantUpdated", 
    "onSessionAdded", 
    "onSessionRemoved", 
    "onSetCaptureDevice", 
    "onSetLocalMicVolume", 
    "onSetLocalSpeakerVolume", 
    "onVoipDestroyed", 
    "onVoipInited", 
    "proto", 
    "requestCaptureDevices", 
    "setCaptureDevice", 
    "setMasterVolume", 
    "setMicMute", 
    "setMicrophoneVolume", 
    "setVoiceActivation", 
    "settingsCore", 
    "usersStorage"
  ], 
  "bases": [
    "VOIP.VOIPHandler.VOIPHandler"
  ]
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__armChannelTokenTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Timers and Scheduling

### VOIP.VOIPManager.VOIPManager._VOIPManager__cancelChannelTokenTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Timers and Scheduling

### VOIP.VOIPManager.VOIPManager._VOIPManager__cancelReloginCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### VOIP.VOIPManager.VOIPManager._VOIPManager__clearDesiredChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__clearUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__dropPendingRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInitFromPrefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__evaluateAutoJoinChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newChannel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__extractDBIDFromURI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__isAnyoneTalking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__isAutoJoinChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__joinChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, password)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__leaveChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, password)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__loginUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__loginUserOnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uri, pwd, isRejoin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, pwd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__muffleMasterVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__muteParticipantForMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbid, mute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__onChannelTokenTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Timers and Scheduling

### VOIP.VOIPManager.VOIPManager._VOIPManager__onChatActionMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbid, muted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Social Features and Communication

### VOIP.VOIPManager.VOIPManager._VOIPManager__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__reloginUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__requestChannelToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### VOIP.VOIPManager.VOIPManager._VOIPManager__requestCredentials

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### VOIP.VOIPManager.VOIPManager._VOIPManager__resetToInitializedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__restoreMasterVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Store and Purchases

### VOIP.VOIPManager.VOIPManager._VOIPManager__sendLeaveChannelCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__setAvailableChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, password)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__setMicMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, muted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__setReloginCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### VOIP.VOIPManager.VOIPManager._VOIPManager__setVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__takeWarningSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Logging and Diagnostics

### VOIP.VOIPManager.VOIPManager.applyChannelSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Damage and Destruction

### VOIP.VOIPManager.VOIPManager.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.enableCurrentChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.enterTestChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.finalise

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getAPI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getCaptureDevicesNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getCurrentCaptureDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getCurrentChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.getVOIPDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.hasDesiredChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain, server, livekitServer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isCurrentChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isInDesiredChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isInTesting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isLiveKit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isLoggedIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isNotInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isParticipantTalking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.isVoiceSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Sound and Audio

### VOIP.VOIPManager.VOIPManager.leaveTestChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onCaptureDevicesArrived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onLoginStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onMuteLocalMic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onNetworkTest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Networking and Protocols

### VOIP.VOIPManager.VOIPManager.onParticipantAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onParticipantRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onParticipantUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onSessionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onSessionRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onSetCaptureDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onSetLocalMicVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onSetLocalSpeakerVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.onVoipDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Damage and Destruction

### VOIP.VOIPManager.VOIPManager.onVoipInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.requestCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### VOIP.VOIPManager.VOIPManager.setCaptureDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.setMasterVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attenuation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.setMicMute

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.setMicrophoneVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attenuation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

### VOIP.VOIPManager.VOIPManager.setVoiceActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.VOIPManager"
}

**Additional Topics:** Sound and Audio

### VOIP.VOIPManager.VOIP_CREDS_MODE_CHANNEL_REFRESH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### VOIP.VOIPManager.VOIP_SUPPORTED_API

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LIVEKIT", 
    "VIVOX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager._BACK_OFF_EXP_RANDOM_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### VOIP.VOIPManager._BACK_OFF_MAX_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Timers and Scheduling

### VOIP.VOIPManager._BACK_OFF_MIN_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Timers and Scheduling

### VOIP.VOIPManager._BACK_OFF_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._LOG_REPEAT_BURST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._LOG_REPEAT_KEYS_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._LOG_REPEAT_WINDOW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### VOIP.VOIPManager._logger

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

**Additional Topics:** Logging and Diagnostics

### VOIP.VOIPManager.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### VOIP.VOIPManager.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### VOIP.VOIPManager.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.proto_getter"
}

### VOIP.VOIPManager.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### VOIP.VOIPManager.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### VOIP.VOIPManager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- VOIP.VOIPManager.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- VOIP.VOIPManager.VOIPHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onSetLocalSpeakerVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onParticipantRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onParticipantUpdated (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onParticipantAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onMuteLocalMic (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onVoipDestroyed (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onLog (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onCaptureDevicesArrived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onNetworkTest (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onLoginStateChange (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onSetLocalMicVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onSessionRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onVoipInited (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onSessionAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPHandler.onSetCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.clearStorages (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_PROPERTY** -> VOIP.VOIPManager.ISettingsCore.isReady (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.revertSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.applySetting (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.fini (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.applyStorages (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_PROPERTY** -> VOIP.VOIPManager.ISettingsCore.interfaceScale (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.packSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.clear (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_PROPERTY** -> VOIP.VOIPManager.ISettingsCore.serverSettings (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.init (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.previewSetting (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.getSetting (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_PROPERTY** -> VOIP.VOIPManager.ISettingsCore.storages (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_PROPERTY** -> VOIP.VOIPManager.ISettingsCore.options (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.applySettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore - **DECLARES_METHOD** -> VOIP.VOIPManager.ISettingsCore.confirmChanges (Runtime class dictionary)
- VOIP.VOIPManager - **IMPORTS** -> Settings (Runtime module namespace reference)
- VOIP.VOIPManager.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager - **IMPORTS** -> gui.shared.utils.backoff (Runtime module namespace reference)
- VOIP.VOIPManager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- VOIP.VOIPManager.VOIPManager - **INHERITS** -> VOIP.VOIPHandler.VOIPHandler (Runtime class __bases__)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__enable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__setReloginCallback (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isInitialized (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isLiveKit (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getCaptureDevicesNames (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isLoggedIn (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelLost (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.setMicMute (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.enableCurrentChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__leaveChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onLog (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getCurrentCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isChannelAvailable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isEnabled (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__onChannelTokenTimeout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isInDesiredChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.setMicrophoneVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onSessionAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.applyChannelSetting (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialReceived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.enable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__evaluateAutoJoinChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__clearDesiredChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onParticipantRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onParticipantUpdated (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isInTesting (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.requestCaptureDevices (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.setCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onDisconnected (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isVoiceSupported (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__loginUserOnCallback (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getCaptureDevices (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onCaptureDevicesArrived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.leaveTestChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialFailed (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__onChatActionMute (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isNotInitialized (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__resetToInitializedState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onSetCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__setVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onVoipInited (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.enterTestChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__armChannelTokenTimeout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__login (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__cancelReloginCallback (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onSetLocalSpeakerVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.setMasterVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUserActionReceived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__isAnyoneTalking (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onConnected (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isCurrentChannelEnabled (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__loginUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getCurrentChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__sendLeaveChannelCommand (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onNetworkTest (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__takeWarningSlot (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__clearUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getAPI (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.hasDesiredChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__joinChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onSetLocalMicVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.getVOIPDomain (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.destroy (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.finalise (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__setMicMute (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__muteParticipantForMe (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__onStateChanged (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__requestCredentials (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__extractDBIDFromURI (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onParticipantAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onMuteLocalMic (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__isAutoJoinChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__restoreMasterVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelAvailable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.initialize (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.setVoiceActivation (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onVoipDestroyed (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUsersListReceived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__reloginUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__getPlayerName (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isParticipantTalking (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__setAvailableChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__requestChannelToken (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onLoginStateChange (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__disable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.onSessionRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__dropPendingRelogin (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__muffleMasterVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager._VOIPManager__cancelChannelTokenTimeout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.logout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPManager.isInitializing (Runtime class dictionary)
- VOIP.VOIPManager.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.USER_TAG - **DECLARES_METHOD** -> VOIP.VOIPManager.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- VOIP.VOIPManager.USER_TAG - **DECLARES_METHOD** -> VOIP.VOIPManager.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- VOIP.VOIPManager.USER_TAG - **DECLARES_METHOD** -> VOIP.VOIPManager.USER_TAG.filterSharedTags (Runtime class dictionary)
- VOIP.VOIPManager.USER_TAG - **DECLARES_METHOD** -> VOIP.VOIPManager.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- VOIP.VOIPManager - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- VOIP.VOIPManager - **IMPORTS** -> logging (Runtime module namespace reference)
- VOIP.VOIPManager.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- VOIP.VOIPManager.MessengerStorageDescriptor - **DECLARES_METHOD** -> VOIP.VOIPManager.MessengerStorageDescriptor.get (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getEmptyGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.reduce (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.all (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getGroupsDict (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.removeUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.isGroupEmpty (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getCount (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage._getServerRevKey (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.removeTags (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.markAsBreaker (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getOpenedGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.setOpenedGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.setUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.setClanMembersList (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.clearBreakers (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.isClanMember (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getUserGuiType (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage._getCachedData (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage._setCachedData (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.addUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.clear (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getList (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.switch (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.isGroupExists (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage - **DECLARES_METHOD** -> VOIP.VOIPManager.UsersStorage.addEmptyGroup (Runtime class dictionary)
- VOIP.VOIPManager.MutedFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- VOIP.VOIPManager.VOIPFsm - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPFsm.reset (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPFsm.getState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPFsm.inNoneState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPFsm.update (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPFsm.start (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPManager.VOIPFsm._VOIPFsm__setState (Runtime class dictionary)
- VOIP.VOIPManager.STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager - **IMPORTS** -> re (Runtime module namespace reference)
- VOIP.VOIPManager.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- VOIP.VOIPManager.range - **DECLARES_METHOD** -> VOIP.VOIPManager.range.count (Runtime class dictionary)
- VOIP.VOIPManager.range - **DECLARES_METHOD** -> VOIP.VOIPManager.range.index (Runtime class dictionary)
- VOIP.VOIPManager.range - **DECLARES_PROPERTY** -> VOIP.VOIPManager.range.stop (Runtime property descriptor)
- VOIP.VOIPManager.range - **DECLARES_PROPERTY** -> VOIP.VOIPManager.range.start (Runtime property descriptor)
- VOIP.VOIPManager.range - **DECLARES_PROPERTY** -> VOIP.VOIPManager.range.step (Runtime property descriptor)
- VOIP.VOIPManager.range - **DECLARES_METHOD** -> VOIP.VOIPManager.range._newrange__getitem_slice (Runtime class dictionary)
- VOIP.VOIPManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- VOIP.VOIPManager - **IMPORTS** -> VOIP.VOIPCommon (Runtime module namespace reference)
- VOIP.VOIPManager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- VOIP.VOIPManager.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- VOIP.VOIPManager.proto_getter - **DECLARES_METHOD** -> VOIP.VOIPManager.proto_getter.get (Runtime class dictionary)
- VOIP.VOIPManager.VOIP_SUPPORTED_API - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager - **IMPORTS** -> Event (Runtime module namespace reference)