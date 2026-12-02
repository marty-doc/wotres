# messenger.proto.xmpp.wrappers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.wrappers
- **Objects:** 67
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.wrappers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/wrappers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ANY_ITEM_LITERAL", 
    "ARENA_GUI_TYPE_LABEL", 
    "BanInfo", 
    "CHAT_STATE", 
    "ChatMessage", 
    "ClanInfo", 
    "ClientInfo", 
    "IGR_TYPE", 
    "MucInfo", 
    "ReprInjector", 
    "WGExtsInfo", 
    "XMPPChannelData", 
    "XMPP_BAN_COMPONENT", 
    "_BanInfoItem", 
    "absolute_import", 
    "lmap", 
    "long", 
    "makeBanInfo", 
    "makeClanInfo", 
    "makeClientInfo", 
    "makeMucInfo", 
    "namedtuple", 
    "time_utils"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ANY_ITEM_LITERAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

all

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ARENA_GUI_TYPE_LABEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.xmpp.wrappers.BanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_items", 
    "getFirstActiveItem", 
    "isBanned"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.BanInfo.getFirstActiveItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.BanInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.BanInfo.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.BanInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.CHAT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVE", 
    "COMPOSING", 
    "GONE", 
    "INACTIVE", 
    "PAUSED", 
    "RANGE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ChatMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "accountAffiliation", 
    "accountDBID", 
    "accountName", 
    "accountRole", 
    "body", 
    "isFinalInHistory", 
    "isHistory", 
    "requestID", 
    "sentAt", 
    "state", 
    "uuid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ChatMessage.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ChatMessage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ClanInfo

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

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ClientInfo(igrID, igrRoomID, gameHost, arenaLabel)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arenaLabel", 
    "gameHost", 
    "igrID", 
    "igrRoomID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ClientInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ClientInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo.arenaLabel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo.gameHost

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo.igrID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.ClientInfo.igrRoomID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.MucInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MucInfo(affiliation, role, statuses)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affiliation", 
    "role", 
    "statuses"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.MucInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.MucInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MucInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.MucInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MucInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.MucInfo.affiliation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.MucInfo.role

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.MucInfo.statuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ReprInjector"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.ReprInjector"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WGExtsInfo(dbID, nickname, client, clan, ban)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ban", 
    "clan", 
    "client", 
    "dbID", 
    "nickname"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WGExtsInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WGExtsInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo.ban

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo.clan

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo.client

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo.dbID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.WGExtsInfo.nickname

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.XMPPChannelData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

XMPPChannelData(name,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.XMPPChannelData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.XMPPChannelData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new XMPPChannelData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.XMPPChannelData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new XMPPChannelData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.XMPPChannelData.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "CLAN", 
    "PREBATTLE", 
    "PRIVATE", 
    "STANDARD", 
    "USER", 
    "_STRING_TO_BITMASK", 
    "fromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_BanInfoItem(source, setter, expiresAt, reason, components, game)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "components", 
    "expiresAt", 
    "game", 
    "reason", 
    "setter", 
    "source"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _BanInfoItem object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _BanInfoItem object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem.components

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem.expiresAt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem.game

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem.reason

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem.setter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers._BanInfoItem.source

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment, Social Features and Communication

### messenger.proto.xmpp.wrappers.long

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

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.wrappers.long.bit_length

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
  "owner_class": "messenger.proto.xmpp.wrappers.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.wrappers.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.makeBanInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.makeClanInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.wrappers.makeClientInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.wrappers.makeMucInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.wrappers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT.fromString (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ChatMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ChatMessage - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ChatMessage.isHistory (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ReprInjector - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ReprInjector - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.xmpp.wrappers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- messenger.proto.xmpp.wrappers._BanInfoItem - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers._BanInfoItem._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers._BanInfoItem._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers._BanInfoItem.game (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers._BanInfoItem._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers._BanInfoItem.setter (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers._BanInfoItem.expiresAt (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers._BanInfoItem.source (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers._BanInfoItem.components (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers._BanInfoItem.reason (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.BanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.BanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.BanInfo.getFirstActiveItem (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.BanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.BanInfo.isBanned (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.long - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.long.conjugate (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.long - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.long.bit_length (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.CHAT_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ClientInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ClientInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.ClientInfo.arenaLabel (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClientInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ClientInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClientInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ClientInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClientInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ClientInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClientInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.ClientInfo.igrRoomID (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClientInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.ClientInfo.gameHost (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClientInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.ClientInfo.igrID (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ClanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.ClanInfo.update (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.MucInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.MucInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.MucInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.MucInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.MucInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.MucInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.MucInfo.affiliation (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.MucInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.MucInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.MucInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.MucInfo.role (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.MucInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.MucInfo.statuses (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.XMPPChannelData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.XMPPChannelData - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.XMPPChannelData.name (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.XMPPChannelData - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.XMPPChannelData._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.XMPPChannelData - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.XMPPChannelData._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.XMPPChannelData - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.XMPPChannelData._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.WGExtsInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.WGExtsInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.wrappers.WGExtsInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.WGExtsInfo.nickname (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.WGExtsInfo.clan (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.WGExtsInfo.dbID (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.WGExtsInfo.client (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.wrappers.WGExtsInfo.ban (Runtime property descriptor)