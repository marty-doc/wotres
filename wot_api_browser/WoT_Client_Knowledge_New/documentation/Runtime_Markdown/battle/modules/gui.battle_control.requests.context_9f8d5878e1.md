# gui.battle_control.requests.context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.requests.context
- **Objects:** 23
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.requests.context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/requests/context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AVATAR_REQUEST_TYPE", 
    "REQUEST_COOLDOWN", 
    "ReprInjector", 
    "RequestCtx", 
    "SendInvitesCtx", 
    "absolute_import", 
    "prb_settings", 
    "truncate_utf8"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.AVATAR_REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SEND_INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.context.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.ReprInjector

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.ReprInjector"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.ReprInjector"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.getWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.setWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.startProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.RequestCtx.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.RequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.SendInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getComment", 
    "getCooldown", 
    "getPlayerIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.SendInvitesCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.SendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.SendInvitesCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.SendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.SendInvitesCtx.getPlayerIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.SendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.SendInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.context.SendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.requests.context.truncate_utf8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (utf8str, maxbytes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.requests.context - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.battle_control.requests.context.RequestCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.clear (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.getRequestType (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.isProcessing (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.getCooldown (Runtime class dictionary)
- gui.battle_control.requests.context.RequestCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.RequestCtx.startProcessing (Runtime class dictionary)
- gui.battle_control.requests.context.AVATAR_REQUEST_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.requests.context.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.context.ReprInjector - **DECLARES_METHOD** -> gui.battle_control.requests.context.ReprInjector.simple (Runtime class dictionary)
- gui.battle_control.requests.context.ReprInjector - **DECLARES_METHOD** -> gui.battle_control.requests.context.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_control.requests.context.SendInvitesCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.battle_control.requests.context.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.SendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.battle_control.requests.context.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.SendInvitesCtx.getComment (Runtime class dictionary)
- gui.battle_control.requests.context.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.SendInvitesCtx.getPlayerIDs (Runtime class dictionary)
- gui.battle_control.requests.context.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.requests.context.SendInvitesCtx.getCooldown (Runtime class dictionary)