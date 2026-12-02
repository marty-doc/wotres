# platform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/platform
- **Objects:** 48
- **Updated:** 2026-12-02 11:22:28

## Objects

### platform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/platform.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "DEV_NULL", 
    "_abspath", 
    "_architecture_split", 
    "_bcd2str", 
    "_default_architecture", 
    "_dist_try_harder", 
    "_follow_symlinks", 
    "_ironpython26_sys_version_parser", 
    "_ironpython_sys_version_parser", 
    "_java_getprop", 
    "_libc_search", 
    "_lsb_release_version", 
    "_mac_ver_gestalt", 
    "_mac_ver_lookup", 
    "_mac_ver_xml", 
    "_node", 
    "_norm_version", 
    "_parse_release_file", 
    "_platform", 
    "_platform_cache", 
    "_popen", 
    "_pypy_sys_version_parser", 
    "_release_filename", 
    "_release_version", 
    "_supported_dists", 
    "_sys_version", 
    "_sys_version_cache", 
    "_sys_version_parser", 
    "_syscmd_file", 
    "_syscmd_uname", 
    "_syscmd_ver", 
    "_uname_cache", 
    "_ver_output", 
    "_win32_getvalue", 
    "architecture", 
    "dist", 
    "java_ver", 
    "libc_ver", 
    "linux_distribution", 
    "mac_ver", 
    "machine", 
    "node", 
    "os", 
    "platform", 
    "popen", 
    "processor", 
    "python_branch", 
    "python_build", 
    "python_compiler", 
    "python_implementation", 
    "python_revision", 
    "python_version", 
    "python_version_tuple", 
    "re", 
    "release", 
    "string", 
    "sys", 
    "system", 
    "system_alias", 
    "uname", 
    "version", 
    "win32_ver"
  ]
}

**Additional Topics:** Platform and System Integration

### platform.DEV_NULL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nul

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### platform._abspath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Platform and System Integration

### platform._architecture_split

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

split(string[, maxsplit = 0])  --> list.
    Split string by the occurrences of pattern.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._bcd2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bcd)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._dist_try_harder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (distname, version, id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._follow_symlinks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filepath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._java_getprop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._mac_ver_gestalt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._mac_ver_lookup

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._mac_ver_xml

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._node

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, XML and Game Configuration

### platform._norm_version

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._parse_release_file

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (firstline)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._platform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._popen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "bufsize", 
    "close", 
    "mode", 
    "pipe", 
    "read", 
    "readlines", 
    "tmpfile"
  ], 
  "bases": []
}

**Additional Topics:** Platform and System Integration

### platform._popen.close

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "platform._popen"
}

**Additional Topics:** Platform and System Integration

### platform._popen.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "platform._popen"
}

**Additional Topics:** Platform and System Integration

### platform._popen.readlines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "platform._popen"
}

**Additional Topics:** Platform and System Integration

### platform._sys_version

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sys_version=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._syscmd_file

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._syscmd_uname

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._syscmd_ver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (system=, release=, version=, supported_platforms=('win32', 'win16', 'dos', 'os2'))

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform._win32_getvalue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.architecture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (executable=D:\Denis\World_of_Tanks_EU\win64\WorldOfTanks.exe, bits=, linkage=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.dist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (distname=, version=, id=, supported_dists=('SuSE', 'debian', 'fedora', 'redhat', 'centos', 'mandrake', 'mandriva', 'rocks')

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.java_ver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (release=, vendor=, vminfo=('', '', ''), osinfo=('', '', ''))

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.libc_ver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (executable=D:\Denis\World_of_Tanks_EU\win64\WorldOfTanks.exe, lib=, version=, chunksize=2048)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.linux_distribution

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (distname=, version=, id=, supported_dists=('SuSE', 'debian', 'fedora', 'redhat', 'centos', 'mandrake', 'mandriva', 'rocks', full_distribution_name=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.mac_ver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (release=, versioninfo=('', '', ''), machine=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.machine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.node

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, XML and Game Configuration

### platform.platform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aliased=0, terse=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.popen

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.processor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.python_branch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.python_build

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.python_compiler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.python_implementation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.python_revision

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.python_version

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.python_version_tuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.release

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.system

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.system_alias

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (system, release, version)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.uname

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.version

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### platform.win32_ver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (release=, version=, csd=, ptype=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

## Relationships

- platform - **IMPORTS** -> re (Runtime module namespace reference)
- platform - **IMPORTS** -> string (Runtime module namespace reference)
- platform - **IMPORTS** -> sys (Runtime module namespace reference)
- platform._popen - **DECLARES_METHOD** -> platform._popen.read (Runtime class dictionary)
- platform._popen - **DECLARES_METHOD** -> platform._popen.close (Runtime class dictionary)
- platform._popen - **DECLARES_METHOD** -> platform._popen.readlines (Runtime class dictionary)
- platform - **IMPORTS** -> os (Runtime module namespace reference)