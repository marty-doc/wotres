# messenger.proto.bw_chat2.wrappers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.wrappers
- **Objects:** 84
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.bw_chat2.wrappers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/wrappers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ArenaDataFactory", 
    "ArenaHistoryIterator", 
    "ArenaMessageVO", 
    "CHAT_TYPE", 
    "ChannelProtoData", 
    "ClanInfo", 
    "IDataFactory", 
    "SearchResultIterator", 
    "SharedUserEntity", 
    "UnitDataFactory", 
    "UnitHistoryIterator", 
    "UnitMessageVO", 
    "_MessageVO", 
    "absolute_import", 
    "long", 
    "makeLocalServerTime", 
    "messageArgs", 
    "namedtuple", 
    "pickle", 
    "transport", 
    "unicode"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "broadcastArgs", 
    "historyIter", 
    "messageVO"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers.IDataFactory"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory.broadcastArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ArenaDataFactory"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory.historyIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ArenaDataFactory"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory.messageVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ArenaDataFactory"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.wrappers.ArenaHistoryIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.wrappers.ArenaMessageVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommonChannel"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers._MessageVO"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.wrappers.CHAT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA", 
    "UNIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.ChannelProtoData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ChannelProtoData(chatType, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatType", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.wrappers.ChannelProtoData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.ChannelProtoData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ChannelProtoData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.ChannelProtoData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ChannelProtoData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.ChannelProtoData.chatType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.ChannelProtoData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.wrappers.ClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play

### messenger.proto.bw_chat2.wrappers.ClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ClanInfo"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play

### messenger.proto.bw_chat2.wrappers.ClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ClanInfo"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play

### messenger.proto.bw_chat2.wrappers.ClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ClanInfo"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play

### messenger.proto.bw_chat2.wrappers.IDataFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "broadcastArgs", 
    "historyIter", 
    "messageVO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.IDataFactory.broadcastArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.IDataFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.IDataFactory.historyIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.IDataFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.IDataFactory.messageVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.IDataFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.SearchResultIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.SharedUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.wrappers.UnitDataFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "broadcastArgs", 
    "historyIter", 
    "messageVO"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers.IDataFactory"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.UnitDataFactory.broadcastArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.UnitDataFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.UnitDataFactory.historyIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.UnitDataFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.UnitDataFactory.messageVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.UnitDataFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.UnitHistoryIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.UnitMessageVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers._MessageVO"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers._MessageVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountDBID", 
    "accountName", 
    "avatarSessionID", 
    "sentAt", 
    "text", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.wrappers.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.wrappers.unicode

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

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.decode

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.encode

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.endswith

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.find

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.istitle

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.rfind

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.rsplit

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.split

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.startswith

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.strip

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.translate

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
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw_chat2.wrappers.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.bw_chat2.wrappers.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.wrappers.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

## Relationships

- messenger.proto.bw_chat2.wrappers.ArenaDataFactory - **INHERITS** -> messenger.proto.bw_chat2.wrappers.IDataFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.ArenaDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ArenaDataFactory.messageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ArenaDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ArenaDataFactory.broadcastArgs (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ArenaDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ArenaDataFactory.historyIter (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.wrappers.ChannelProtoData.settings (Runtime property descriptor)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ChannelProtoData._make (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.wrappers.ChannelProtoData.chatType (Runtime property descriptor)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ChannelProtoData._replace (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ChannelProtoData._asdict (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.CHAT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.IDataFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.IDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.IDataFactory.messageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.IDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.IDataFactory.broadcastArgs (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.IDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.IDataFactory.historyIter (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers._MessageVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.UnitMessageVO - **INHERITS** -> messenger.proto.bw_chat2.wrappers._MessageVO (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.upper (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.isnumeric (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.startswith (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.lstrip (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.rpartition (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.replace (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.isdigit (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.endswith (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.splitlines (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.expandtabs (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.strip (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.ljust (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.isdecimal (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.rjust (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.isalnum (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.rindex (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.capitalize (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.format (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.find (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.decode (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.isalpha (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.split (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.rstrip (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode._formatter_parser (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.translate (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.istitle (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.index (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.swapcase (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.islower (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.zfill (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.rsplit (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.encode (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.count (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.lower (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.join (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.center (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.partition (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.rfind (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.isspace (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode._formatter_field_name_split (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.title (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.unicode.isupper (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ArenaMessageVO - **INHERITS** -> messenger.proto.bw_chat2.wrappers._MessageVO (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory - **INHERITS** -> messenger.proto.bw_chat2.wrappers.IDataFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.UnitDataFactory.messageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.UnitDataFactory.broadcastArgs (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.UnitDataFactory.historyIter (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers - **IMPORTS** -> gui.shared.utils.transport (Runtime module namespace reference)
- messenger.proto.bw_chat2.wrappers.ClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.ClanInfo - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ClanInfo - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ClanInfo - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.ClanInfo.update (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.long - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.long.conjugate (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.long - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.long.bit_length (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.wrappers.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)