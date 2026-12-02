# messenger.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters
- **Objects:** 82
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "NCContextItemFormatter", 
    "NC_CONTEXT_ITEM_TYPE", 
    "SysMsgExtraData", 
    "TimeFormatter", 
    "_SMILEY_BREAK", 
    "_SMILEY_TRIGGERS_RE", 
    "_logger", 
    "absolute_import", 
    "auto_boxes_subformatters", 
    "backport", 
    "chat_message", 
    "collections_by_type", 
    "escapeSmileys", 
    "g_settings", 
    "getTime", 
    "gmtime", 
    "logging", 
    "namedtuple", 
    "personal_missions_formatters", 
    "personal_reserves", 
    "re", 
    "service_channel", 
    "service_channel_helpers", 
    "time_utils", 
    "token_quest_subformatters", 
    "unicode", 
    "users_messages", 
    "wot_plus"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.NCContextItemFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_formats", 
    "_makeLocalTimeString", 
    "getDateTimeFormat", 
    "getFractionalFormat", 
    "getGoldFormat", 
    "getIntegralFormat", 
    "getItemFormat", 
    "getLongDateFormat", 
    "getLongTimeFormat", 
    "getNiceNumberFormat", 
    "getShortDateFormat", 
    "getShortTimeFormat", 
    "getStringFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter._makeLocalTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getDateTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getFractionalFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getGoldFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getIntegralFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getItemFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType, itemValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getLongDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getNiceNumberFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NCContextItemFormatter.getStringFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.NCContextItemFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.NC_CONTEXT_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DATETIME", 
    "FRACTIONAL", 
    "GOLD", 
    "INTEGRAL", 
    "LONG_DATE", 
    "LONG_TIME", 
    "NICE_NUMBER", 
    "SHORT_DATE", 
    "SHORT_TIME", 
    "STRING"
  ], 
  "bases": []
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.SysMsgExtraData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SysMsgExtraData(type, data)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.SysMsgExtraData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.SysMsgExtraData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.SysMsgExtraData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SysMsgExtraData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.SysMsgExtraData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.SysMsgExtraData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SysMsgExtraData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.SysMsgExtraData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.SysMsgExtraData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.SysMsgExtraData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.SysMsgExtraData.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.SysMsgExtraData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters._logger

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.formatters.escapeSmileys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.getTime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.gmtime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

gmtime([seconds]) -> (tm_year, tm_mon, tm_mday, tm_hour, tm_min,
                       tm_sec, tm_wday, tm_yday, tm_isdst)

Convert seconds since the Epoch to a time tuple expressing UTC (a.k.a.
GMT).  When 'seconds' is not passed in, convert the current time instead.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.unicode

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

### messenger.formatters.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.decode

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.encode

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.endswith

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.find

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.istitle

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.rfind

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.rsplit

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.split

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.startswith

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.strip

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.translate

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
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

## Relationships

- messenger.formatters - **IMPORTS** -> messenger.formatters.service_channel (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> messenger.formatters.collections_by_type (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> messenger.formatters.personal_reserves (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- messenger.formatters - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- messenger.formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.upper (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.isnumeric (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.startswith (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.lstrip (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.rpartition (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.replace (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.isdigit (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.endswith (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.splitlines (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.expandtabs (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.strip (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.ljust (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.isdecimal (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.rjust (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.isalnum (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.rindex (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.capitalize (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.format (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.find (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.decode (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.isalpha (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.split (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.rstrip (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode._formatter_parser (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.translate (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.istitle (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.index (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.swapcase (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.islower (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.zfill (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.rsplit (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.encode (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.count (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.lower (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.join (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.center (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.partition (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.rfind (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.isspace (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode._formatter_field_name_split (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.title (Runtime class dictionary)
- messenger.formatters.unicode - **DECLARES_METHOD** -> messenger.formatters.unicode.isupper (Runtime class dictionary)
- messenger.formatters - **IMPORTS** -> messenger.formatters.auto_boxes_subformatters (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> messenger.formatters.personal_missions_formatters (Runtime module namespace reference)
- messenger.formatters.SysMsgExtraData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.SysMsgExtraData - **DECLARES_METHOD** -> messenger.formatters.SysMsgExtraData._make (Runtime class dictionary)
- messenger.formatters.SysMsgExtraData - **DECLARES_PROPERTY** -> messenger.formatters.SysMsgExtraData.type (Runtime property descriptor)
- messenger.formatters.SysMsgExtraData - **DECLARES_METHOD** -> messenger.formatters.SysMsgExtraData._replace (Runtime class dictionary)
- messenger.formatters.SysMsgExtraData - **DECLARES_METHOD** -> messenger.formatters.SysMsgExtraData._asdict (Runtime class dictionary)
- messenger.formatters.SysMsgExtraData - **DECLARES_PROPERTY** -> messenger.formatters.SysMsgExtraData.data (Runtime property descriptor)
- messenger.formatters - **IMPORTS** -> logging (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> messenger.formatters.wot_plus (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> messenger.formatters.users_messages (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> messenger.formatters.service_channel_helpers (Runtime module namespace reference)
- messenger.formatters.NCContextItemFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getIntegralFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getGoldFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getLongDateFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getFractionalFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getStringFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getItemFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter._makeLocalTimeString (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getDateTimeFormat (Runtime class dictionary)
- messenger.formatters.NCContextItemFormatter - **DECLARES_METHOD** -> messenger.formatters.NCContextItemFormatter.getNiceNumberFormat (Runtime class dictionary)
- messenger.formatters - **IMPORTS** -> re (Runtime module namespace reference)
- messenger.formatters.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- messenger.formatters - **IMPORTS** -> messenger.formatters.chat_message (Runtime module namespace reference)
- messenger.formatters - **IMPORTS** -> messenger.formatters.token_quest_subformatters (Runtime module namespace reference)