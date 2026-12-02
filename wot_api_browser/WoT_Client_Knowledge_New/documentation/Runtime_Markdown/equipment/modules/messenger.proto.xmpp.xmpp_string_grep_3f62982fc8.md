# messenger.proto.xmpp.xmpp_string_grep

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.xmpp_string_grep
- **Objects:** 61
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.xmpp_string_grep

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/xmpp_string_grep.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "NodePrep", 
    "ResourcePrep", 
    "SoftException", 
    "XmppStringPrepError", 
    "_NODE_PREP_PROHIBITED", 
    "_StringPrepProfile", 
    "_isCharProhibited", 
    "_isCharUnassigned", 
    "absolute_import", 
    "doMappingSpaceChars", 
    "doMappingToNothing", 
    "inNodeProhibitedChars", 
    "lmap", 
    "normalizeToNFC", 
    "normalizeToNFKC", 
    "stringprep", 
    "unicode", 
    "unicodedata"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.SoftException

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.XmppStringPrepError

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_bidi", 
    "_checkBidi", 
    "_checkProhibited", 
    "_checkUnassigned", 
    "_doMapping", 
    "_doNormalization", 
    "_mapping", 
    "_normalization", 
    "_prohibited", 
    "_unassigned", 
    "prepare"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkBidi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkProhibited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkUnassigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doNormalization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

**Additional Topics:** Penetration and Ricochets, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._isCharProhibited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (table, char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep._isCharUnassigned

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (table, char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.doMappingSpaceChars

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.doMappingToNothing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.inNodeProhibitedChars

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.xmpp_string_grep.lmap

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

### messenger.proto.xmpp.xmpp_string_grep.normalizeToNFC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.normalizeToNFKC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode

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

### messenger.proto.xmpp.xmpp_string_grep.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.decode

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.encode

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.endswith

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.find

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.istitle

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.rfind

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.rsplit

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.split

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.startswith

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.strip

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.translate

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
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_grep.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

## Relationships

- messenger.proto.xmpp.xmpp_string_grep - **IMPORTS** -> unicodedata (Runtime module namespace reference)
- messenger.proto.xmpp.xmpp_string_grep - **IMPORTS** -> stringprep (Runtime module namespace reference)
- messenger.proto.xmpp.xmpp_string_grep.XmppStringPrepError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile.prepare (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doNormalization (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkUnassigned (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkBidi (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doMapping (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkProhibited (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.upper (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.isnumeric (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.startswith (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.lstrip (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.rpartition (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.replace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.isdigit (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.endswith (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.splitlines (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.expandtabs (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.strip (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.ljust (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.isdecimal (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.rjust (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.isalnum (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.rindex (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.capitalize (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.format (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.find (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.decode (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.isalpha (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.split (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.rstrip (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode._formatter_parser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.translate (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.istitle (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.index (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.swapcase (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.islower (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.zfill (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.rsplit (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.encode (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.count (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.lower (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.join (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.center (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.partition (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.rfind (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.isspace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode._formatter_field_name_split (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.title (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.unicode - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_grep.unicode.isupper (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)