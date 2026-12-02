# messenger.formatters.users_messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters.users_messages
- **Objects:** 9
- **Updated:** 2026-12-02 11:21:46

## Objects

### messenger.formatters.users_messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/users_messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONTACT_LIMIT", 
    "GUI_SETTINGS", 
    "MESSENGER_I18N_FILE", 
    "USER_ACTION_ID", 
    "_userTransferUserMsgKeys", 
    "absolute_import", 
    "getBroadcastIsInCoolDownMessage", 
    "getUserActionReceivedMessage", 
    "i18n", 
    "makeFriendshipRequestText", 
    "makeHtmlString"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.users_messages.CONTACT_LIMIT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BLOCK_MAX_COUNT", 
    "GROUPS_MAX_COUNT", 
    "GROUP_MAX_LENGTH", 
    "GROUP_MIN_LENGTH", 
    "NOTES_PER_PAGE", 
    "NOTE_MAX_CHARS_COUNT", 
    "NOTE_MIN_CHARS_COUNT", 
    "ROSTER_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.users_messages.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.users_messages.MESSENGER_I18N_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

messenger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.users_messages.USER_ACTION_ID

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

### messenger.formatters.users_messages.getBroadcastIsInCoolDownMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (coolDown)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.users_messages.getUserActionReceivedMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionIndex, user)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.users_messages.makeFriendshipRequestText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (user, error)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Localization and Text, Missions and Objectives

### messenger.formatters.users_messages.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.formatters.users_messages.CONTACT_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.users_messages.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.users_messages - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.formatters.users_messages - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)