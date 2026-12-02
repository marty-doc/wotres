# external_strings_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/external_strings_utils
- **Objects:** 95
- **Updated:** 2026-12-02 10:58:57

## Objects

### external_strings_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/external_strings_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "CLAN_DESCR_MAX_BYTES", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_BYTES", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CREDENTIALS_RESTRICTION", 
    "CREDENTIALS_RESTRICTION_SET", 
    "InvalidStringValueException", 
    "LOG_CURRENT_EXCEPTION", 
    "SoftException", 
    "TextRestrictionsBasic", 
    "TextRestrictionsCT", 
    "TextRestrictionsChinese", 
    "TextRestrictionsKorea", 
    "TextRestrictionsSandbox", 
    "_ACCOUNT_NAME_MAX_LENGTH", 
    "_ACCOUNT_NAME_MIN_LENGTH", 
    "_ACCOUNT_NAME_MIN_LENGTH_REG", 
    "_ACCOUNT_NAME_RE", 
    "_CLAN_ABBREV_MAX_LENGTH", 
    "_CLAN_ABBREV_RE", 
    "_CLAN_NAME_MAX_LENGTH", 
    "_LOGIN_NAME_MAX_LENGTH", 
    "_LOGIN_NAME_MIN_LENGTH", 
    "_LOGIN_NAME_RE", 
    "_MAX_NORMALIZED_NAME_BYTES", 
    "_REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "_UPPERCASE_CLAN_ABBREV", 
    "_decode_utf8_len_byte", 
    "_is_utf8_first_byte", 
    "_is_utf8_one_byte", 
    "absolute_import", 
    "chr", 
    "escapeSQL", 
    "forgeAccountNormalizedName", 
    "getClanAbbrevMaxLength", 
    "isAccountLoginValid", 
    "isAccountNameValid", 
    "isChannelNameValid", 
    "isClanAbbrevValid", 
    "isClanNameValid", 
    "lrange", 
    "normalize_utf8", 
    "normalizedAccountLogin", 
    "normalizedAccountName", 
    "normalizedClanAbbrev", 
    "normalizedClanName", 
    "normalized_unicode_trim", 
    "normalized_unicode_trim_and_lowercase", 
    "normalized_unicode_trim_u", 
    "re", 
    "strtobool", 
    "textRestrictions", 
    "truncate_utf8", 
    "unicode", 
    "unicode_from_utf8", 
    "unicodedata", 
    "unpackByte", 
    "utf8_accepted", 
    "xrange"
  ]
}

### external_strings_utils.CLAN_DESCR_MAX_BYTES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.CLAN_DESCR_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.CLAN_MOTTO_MAX_BYTES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.CLAN_MOTTO_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.CREDENTIALS_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BASIC", 
    "CHINESE", 
    "CT", 
    "KOREA", 
    "SANDBOX"
  ], 
  "bases": []
}

### external_strings_utils.CREDENTIALS_RESTRICTION_SET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### external_strings_utils.InvalidStringValueException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### external_strings_utils.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### external_strings_utils.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### external_strings_utils.TextRestrictionsBasic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### external_strings_utils.TextRestrictionsCT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "CT_POSTFIX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsBasic"
  ]
}

**Additional Topics:** Localization and Text

### external_strings_utils.TextRestrictionsChinese

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsBasic"
  ]
}

**Additional Topics:** Localization and Text

### external_strings_utils.TextRestrictionsKorea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsChinese"
  ]
}

**Additional Topics:** Localization and Text

### external_strings_utils.TextRestrictionsSandbox

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH", 
    "ACCOUNT_NAME_MIN_LENGTH_REG", 
    "ACCOUNT_NAME_RE", 
    "CLAN_ABBREV_MAX_LENGTH", 
    "CLAN_ABBREV_RE", 
    "CLAN_DESCR_MAX_LENGTH", 
    "CLAN_MOTTO_MAX_LENGTH", 
    "CLAN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MAX_LENGTH", 
    "LOGIN_NAME_MIN_LENGTH", 
    "LOGIN_NAME_RE", 
    "REQUIRE_NORMALIZED_CLAN_ABBREV", 
    "SANDBOX_POSTFIX_LENGTH", 
    "UPPERCASE_CLAN_ABBREV"
  ], 
  "bases": [
    "external_strings_utils.TextRestrictionsBasic"
  ]
}

**Additional Topics:** Localization and Text

### external_strings_utils._ACCOUNT_NAME_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### external_strings_utils._ACCOUNT_NAME_MIN_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### external_strings_utils._ACCOUNT_NAME_MIN_LENGTH_REG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### external_strings_utils._CLAN_ABBREV_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils._CLAN_NAME_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

70

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils._LOGIN_NAME_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### external_strings_utils._LOGIN_NAME_MIN_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### external_strings_utils._MAX_NORMALIZED_NAME_BYTES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

96

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### external_strings_utils._REQUIRE_NORMALIZED_CLAN_ABBREV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils._UPPERCASE_CLAN_ABBREV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Clans and Team Play

### external_strings_utils._decode_utf8_len_byte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (byte)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils._is_utf8_first_byte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (byte)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils._is_utf8_one_byte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (byte)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.chr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.escapeSQL

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.forgeAccountNormalizedName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (origNormalizedName, centerID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.getClanAbbrevMaxLength

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.isAccountLoginValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.isAccountNameValid

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.isChannelNameValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.isClanAbbrevValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (abbrev)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.isClanNameValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### external_strings_utils.normalize_utf8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (utf8str)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.normalizedAccountLogin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.normalizedAccountName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.normalizedClanAbbrev

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (abbrev)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.normalizedClanName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### external_strings_utils.normalized_unicode_trim

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.normalized_unicode_trim_and_lowercase

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.normalized_unicode_trim_u

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.strtobool

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.truncate_utf8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (utf8str, maxbytes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode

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

**Additional Topics:** Localization and Text

### external_strings_utils.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.decode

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.encode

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.endswith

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.find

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.istitle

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.rfind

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.rsplit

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.split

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.startswith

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.strip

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.translate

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
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "external_strings_utils.unicode"
}

**Additional Topics:** Localization and Text

### external_strings_utils.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.unpackByte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### external_strings_utils.utf8_accepted

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### external_strings_utils.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- external_strings_utils.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- external_strings_utils.TextRestrictionsKorea - **INHERITS** -> external_strings_utils.TextRestrictionsChinese (Runtime class __bases__)
- external_strings_utils.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.upper (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.isnumeric (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.startswith (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.lstrip (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.rpartition (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.replace (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.isdigit (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.endswith (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.splitlines (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.expandtabs (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.strip (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.ljust (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.isdecimal (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.rjust (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.isalnum (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.rindex (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.capitalize (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.format (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.find (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.decode (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.isalpha (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.split (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.rstrip (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode._formatter_parser (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.translate (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.istitle (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.index (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.swapcase (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.islower (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.zfill (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.rsplit (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.encode (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.count (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.lower (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.join (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.center (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.partition (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.rfind (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.isspace (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode._formatter_field_name_split (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.title (Runtime class dictionary)
- external_strings_utils.unicode - **DECLARES_METHOD** -> external_strings_utils.unicode.isupper (Runtime class dictionary)
- external_strings_utils.TextRestrictionsSandbox - **INHERITS** -> external_strings_utils.TextRestrictionsBasic (Runtime class __bases__)
- external_strings_utils - **IMPORTS** -> re (Runtime module namespace reference)
- external_strings_utils.InvalidStringValueException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- external_strings_utils.TextRestrictionsCT - **INHERITS** -> external_strings_utils.TextRestrictionsBasic (Runtime class __bases__)
- external_strings_utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- external_strings_utils - **IMPORTS** -> unicodedata (Runtime module namespace reference)
- external_strings_utils.TextRestrictionsBasic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- external_strings_utils.TextRestrictionsChinese - **INHERITS** -> external_strings_utils.TextRestrictionsBasic (Runtime class __bases__)