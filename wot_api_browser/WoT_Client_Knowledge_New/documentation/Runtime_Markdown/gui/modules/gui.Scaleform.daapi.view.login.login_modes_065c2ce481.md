# gui.Scaleform.daapi.view.login.login_modes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.login.login_modes
- **Objects:** 73
- **Updated:** 2026-12-02 11:02:40

## Objects

### gui.Scaleform.daapi.view.login.login_modes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/login/login_modes/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CredentialsMode", 
    "GUI_SETTINGS", 
    "ILoginManager", 
    "SocialMode", 
    "SteamMode", 
    "WgcMode", 
    "absolute_import", 
    "base_mode", 
    "base_wgc_mode", 
    "createLoginMode", 
    "credentials_mode", 
    "dependency", 
    "social_mode", 
    "steam_mode", 
    "typing", 
    "wgc_mode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CredentialsMode__validateCredentials", 
    "doLogin", 
    "firstRun", 
    "isToken2", 
    "login", 
    "onPopulate", 
    "password", 
    "rememberPassVisible", 
    "rememberUser", 
    "resetToken", 
    "setRememberPassword", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode._CredentialsMode__validateCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (userName, password, isToken2Login)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.doLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName, password, serverName, isSocialToken2Login)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.isToken2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.login

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.password

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberPassVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberUser

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.resetToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.setRememberPassword

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.updateForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.CredentialsMode"
}

### gui.Scaleform.daapi.view.login.login_modes.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.ILoginManager"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_SocialMode__getLogoutWarning", 
    "_SocialMode__getTooltipBody", 
    "_SocialMode__getTooltipHeader", 
    "_SocialMode__onLoginRejected", 
    "_SocialMode__setSocialDataList", 
    "_connectionMgr", 
    "changeAccount", 
    "destroy", 
    "doLogin", 
    "doSocialLogin", 
    "isToken2", 
    "login", 
    "onPopulate", 
    "password", 
    "rememberPassVisible", 
    "rememberUser", 
    "resetToken", 
    "setRememberPassword", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getLogoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (socialNetworkName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (socialNetworkName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__onLoginRejected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__setSocialDataList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.changeAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.doLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.doSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.isToken2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.login

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.password

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberPassVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberUser

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.resetToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.setRememberPassword

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SocialMode.updateForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SocialMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SteamMode__checkWgcAvailable", 
    "_SteamMode__gameplay", 
    "_SteamMode__onDialogCallback", 
    "_onWgcError", 
    "onPopulate", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__checkWgcAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__onDialogCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode._onWgcError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode.onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.SteamMode.updateForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_WgcMode__stop", 
    "_onWgcError", 
    "changeAccount", 
    "destroy", 
    "doLogin", 
    "doSocialLogin", 
    "login", 
    "onPopulate", 
    "skipRejectionError", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode._WgcMode__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode._onWgcError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.changeAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.doLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName, password, serverName, isSocialToken2Login)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.doSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.login

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.skipRejectionError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.WgcMode.updateForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.WgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.createLoginMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.login.login_modes.SteamMode - **INHERITS** -> gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__checkWgcAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SteamMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SteamMode._SteamMode__onDialogCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SteamMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SteamMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.servers (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.stopWgc (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.getPreference (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> gui.Scaleform.daapi.view.login.login_modes.social_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> gui.Scaleform.daapi.view.login.login_modes.wgc_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> gui.Scaleform.daapi.view.login.login_modes.base_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **INHERITS** -> gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberUser (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode._CredentialsMode__validateCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.resetToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.isToken2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.rememberPassVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.setRememberPassword (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.password (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.CredentialsMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.CredentialsMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes - **IMPORTS** -> gui.Scaleform.daapi.view.login.login_modes.credentials_mode (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **INHERITS** -> gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberUser (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__onLoginRejected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.resetToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__setSocialDataList (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.rememberPassVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.password (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.doSocialLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getLogoutWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.changeAccount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.isToken2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.setRememberPassword (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode._SocialMode__getTooltipBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.SocialMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.SocialMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **INHERITS** -> gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.changeAccount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.doSocialLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode._WgcMode__stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.skipRejectionError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.WgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.WgcMode.onPopulate (Runtime class dictionary)