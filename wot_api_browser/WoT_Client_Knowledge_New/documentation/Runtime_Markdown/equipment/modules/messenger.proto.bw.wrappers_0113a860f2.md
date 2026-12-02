# messenger.proto.bw.wrappers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw.wrappers
- **Objects:** 93
- **Updated:** 2026-12-02 11:21:55

## Objects

### messenger.proto.bw.wrappers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/wrappers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ChannelDataWrapper", 
    "ChatActionWrapper", 
    "SYS_MESSAGE_IMPORTANCE", 
    "ServiceChannelMessage", 
    "_ChannelData", 
    "_ChatActionData", 
    "_ServiceChannelData", 
    "_time", 
    "absolute_import", 
    "namedtuple", 
    "unicode"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers.ChannelDataWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.wrappers._ChannelData"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers.ChatActionWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.wrappers._ChatActionData"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers.ServiceChannelMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromChatAction", 
    "isHighImportance"
  ], 
  "bases": [
    "messenger.proto.bw.wrappers._ServiceChannelData"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers.ServiceChannelMessage.fromChatAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.ServiceChannelMessage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers.ServiceChannelMessage.isHighImportance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers.ServiceChannelMessage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ChannelData(id, channelName, owner, ownerName, isReadOnly, isSystem, isSecured, greeting, flags, notifyFlags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "channelName", 
    "flags", 
    "greeting", 
    "id", 
    "isReadOnly", 
    "isSecured", 
    "isSystem", 
    "notifyFlags", 
    "owner", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ChannelData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ChannelData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.channelName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.greeting

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.isReadOnly

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.isSecured

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.isSystem

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.notifyFlags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.owner

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChannelData.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ChatActionData(action, channel, actionResponse, group, originator, originatorNickName, requestID, time, sentTime, flags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "action", 
    "actionResponse", 
    "channel", 
    "flags", 
    "group", 
    "originator", 
    "originatorNickName", 
    "requestID", 
    "sentTime", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication, Missions and Objectives

### messenger.proto.bw.wrappers._ChatActionData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ChatActionData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ChatActionData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.action

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.actionResponse

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw.wrappers._ChatActionData.channel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.group

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.originator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.originatorNickName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.requestID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw.wrappers._ChatActionData.sentTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ChatActionData.time

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ServiceChannelData(messageId, userId, type, importance, active, personal, sentTime, startedAt, finishedAt, createdAt, data)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "active", 
    "createdAt", 
    "data", 
    "finishedAt", 
    "importance", 
    "messageId", 
    "personal", 
    "sentTime", 
    "startedAt", 
    "type", 
    "userId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ServiceChannelData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ServiceChannelData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.active

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.createdAt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.finishedAt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.importance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.messageId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.personal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.sentTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.startedAt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers._ServiceChannelData.userId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.wrappers.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.wrappers.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

## Relationships

- messenger.proto.bw.wrappers._ChannelData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.isSystem (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ChannelData._make (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.notifyFlags (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ChannelData._replace (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ChannelData._asdict (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.ownerName (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.id (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.channelName (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.isReadOnly (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.isSecured (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.greeting (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.owner (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChannelData.flags (Runtime property descriptor)
- messenger.proto.bw.wrappers.ChatActionWrapper - **INHERITS** -> messenger.proto.bw.wrappers._ChatActionData (Runtime class __bases__)
- messenger.proto.bw.wrappers.ServiceChannelMessage - **INHERITS** -> messenger.proto.bw.wrappers._ServiceChannelData (Runtime class __bases__)
- messenger.proto.bw.wrappers.ServiceChannelMessage - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers.ServiceChannelMessage.isHighImportance (Runtime property descriptor)
- messenger.proto.bw.wrappers.ServiceChannelMessage - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.ServiceChannelMessage.fromChatAction (Runtime class dictionary)
- messenger.proto.bw.wrappers - **IMPORTS** -> time (Runtime module namespace reference)
- messenger.proto.bw.wrappers.ChannelDataWrapper - **INHERITS** -> messenger.proto.bw.wrappers._ChannelData (Runtime class __bases__)
- messenger.proto.bw.wrappers._ServiceChannelData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.sentTime (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.importance (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.userId (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ServiceChannelData._replace (Runtime class dictionary)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.finishedAt (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ServiceChannelData._asdict (Runtime class dictionary)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.active (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.data (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.createdAt (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.personal (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ServiceChannelData._make (Runtime class dictionary)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.messageId (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.startedAt (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ServiceChannelData.type (Runtime property descriptor)
- messenger.proto.bw.wrappers.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.upper (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.isnumeric (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.startswith (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.lstrip (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.rpartition (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.replace (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.isdigit (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.endswith (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.splitlines (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.expandtabs (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.strip (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.ljust (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.isdecimal (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.rjust (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.isalnum (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.rindex (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.capitalize (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.format (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.find (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.decode (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.isalpha (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.split (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.rstrip (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode._formatter_parser (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.translate (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.istitle (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.index (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.swapcase (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.islower (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.zfill (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.rsplit (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.encode (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.count (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.lower (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.join (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.center (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.partition (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.rfind (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.isspace (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode._formatter_field_name_split (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.title (Runtime class dictionary)
- messenger.proto.bw.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw.wrappers.unicode.isupper (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChatActionData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.originator (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.sentTime (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ChatActionData._make (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ChatActionData._replace (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_METHOD** -> messenger.proto.bw.wrappers._ChatActionData._asdict (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.requestID (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.actionResponse (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.group (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.flags (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.time (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.action (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.originatorNickName (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData - **DECLARES_PROPERTY** -> messenger.proto.bw.wrappers._ChatActionData.channel (Runtime property descriptor)