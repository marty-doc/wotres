# gui.shared.view_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.view_helpers
- **Objects:** 41
- **Updated:** 2026-12-02 11:17:35

## Objects

### gui.shared.view_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/view_helpers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ClanEmblemsHelper", 
    "CooldownHelper", 
    "UsersInfoController", 
    "UsersInfoHelper", 
    "absolute_import", 
    "blur_manager", 
    "emblems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.ClanEmblemsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClanEmblemsHelper__default", 
    "_ClanEmblemsHelper__makeRequest", 
    "getDefaultClanEmblem", 
    "onClanEmblem128x128Received", 
    "onClanEmblem16x16Received", 
    "onClanEmblem256x256Received", 
    "onClanEmblem32x32Received", 
    "onClanEmblem64x64Received", 
    "requestClanEmblem128x128", 
    "requestClanEmblem16x16", 
    "requestClanEmblem256x256", 
    "requestClanEmblem32x32", 
    "requestClanEmblem64x64"
  ], 
  "bases": [
    "gui.shared.image_helper.ImageHelper"
  ]
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, size, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.ClanEmblemsHelper.getDefaultClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem16x16Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem256x256Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem64x64Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem128x128

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem256x256

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem64x64

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper"
}

**Additional Topics:** User Interface, Clans and Team Play, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.CooldownHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_cancelCallback", 
    "_checkCooldowns", 
    "_handleSetCoolDown", 
    "_loadCallback", 
    "_onCooldownTimeLeft", 
    "isInCooldown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper._cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers

### gui.shared.view_helpers.CooldownHelper._checkCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper._handleSetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper._loadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers

### gui.shared.view_helpers.CooldownHelper._onCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface, Clans and Team Play

### gui.shared.view_helpers.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper"
}

**Additional Topics:** User Interface, Client-Server Communication

## Relationships

- gui.shared.view_helpers - **IMPORTS** -> gui.shared.view_helpers.UsersInfoController (Runtime module namespace reference)
- gui.shared.view_helpers - **IMPORTS** -> gui.shared.view_helpers.emblems (Runtime module namespace reference)
- gui.shared.view_helpers.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.fini (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **INHERITS** -> gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.stop (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.start (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.shared.view_helpers - **IMPORTS** -> gui.shared.view_helpers.blur_manager (Runtime module namespace reference)