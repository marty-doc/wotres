# gui.login.Preferences

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.login.Preferences
- **Objects:** 12
- **Updated:** 2026-12-02 11:14:28

## Objects

### gui.login.Preferences

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/login/Preferences.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_URL", 
    "BigWorld", 
    "GUI_SETTINGS", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "Preferences", 
    "Settings", 
    "_LOG_PERSONAL_DATA", 
    "_crypt", 
    "_decrypt", 
    "constants", 
    "json"
  ]
}

**Additional Topics:** User Interface

### gui.login.Preferences.AUTO_LOGIN_QUERY_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

auto.login.app:0000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.login.Preferences.GUI_SETTINGS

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.login.Preferences.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.login.Preferences.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.login.Preferences.Preferences

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Preferences__invalidateSettingsSanity", 
    "_Preferences__readOldPreferencesFormat", 
    "writeLoginInfo"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** User Interface

### gui.login.Preferences.Preferences._Preferences__invalidateSettingsSanity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Preferences.Preferences"
}

**Additional Topics:** User Interface, Resources and Configuration, Security and Validation, XML and Game Configuration

### gui.login.Preferences.Preferences._Preferences__readOldPreferencesFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Preferences.Preferences"
}

**Additional Topics:** User Interface

### gui.login.Preferences.Preferences.writeLoginInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.Preferences.Preferences"
}

**Additional Topics:** User Interface

### gui.login.Preferences._LOG_PERSONAL_DATA

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.login.Preferences._crypt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.login.Preferences._decrypt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.login.Preferences.Preferences - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.login.Preferences.Preferences - **DECLARES_METHOD** -> gui.login.Preferences.Preferences.writeLoginInfo (Runtime class dictionary)
- gui.login.Preferences.Preferences - **DECLARES_METHOD** -> gui.login.Preferences.Preferences._Preferences__readOldPreferencesFormat (Runtime class dictionary)
- gui.login.Preferences.Preferences - **DECLARES_METHOD** -> gui.login.Preferences.Preferences._Preferences__invalidateSettingsSanity (Runtime class dictionary)
- gui.login.Preferences - **IMPORTS** -> Settings (Runtime module namespace reference)
- gui.login.Preferences - **IMPORTS** -> json (Runtime module namespace reference)
- gui.login.Preferences - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.login.Preferences - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.Preferences - **IMPORTS** -> constants (Runtime module namespace reference)