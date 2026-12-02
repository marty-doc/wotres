# gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow
- **Objects:** 55
- **Updated:** 2026-12-02 11:01:22

## Objects

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/StrongholdSendInvitesWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "INVITES", 
    "Response", 
    "ResponseCodes", 
    "SendInvitesExternalBattleUnitCtx", 
    "SendInvitesWindow", 
    "StrongholdSendInvitesWindow", 
    "SystemMessages", 
    "UsersInfoHelper", 
    "absolute_import", 
    "partial"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.INVITES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "CLANS_STATE_APP_ACCEPTED", 
    "CLANS_STATE_APP_DECLINED", 
    "CLANS_STATE_APP_ERROR_INCLANENTERCOOLDOWN", 
    "CLANS_STATE_INVITE_ACCEPTED", 
    "CLANS_STATE_INVITE_DECLINED", 
    "CLANS_STATE_INVITE_ERROR_INCLANENTERCOOLDOWN", 
    "CLAN_APPLICATIONS_BUTTONS_DETAILS", 
    "CLAN_APPLICATIONS_COMMENT", 
    "CLAN_APPLICATIONS_TITLE", 
    "CLAN_APPLICATION_COMMENT", 
    "CLAN_APPLICATION_TITLE", 
    "CLAN_INVITE_COMMENT", 
    "CLAN_INVITE_TITLE", 
    "CLAN_PERSONAL_INVITES_BUTTONS_DETAILS", 
    "CLAN_PERSONAL_INVITES_TITLE", 
    "ERRORS_CREATIONNOTALLOWED", 
    "ERRORS_INVALID", 
    "ERRORS_INVITENOTSUPPORTED", 
    "ERRORS_RECEIVERIGNORESENDER", 
    "ERRORS_SELFINVITE", 
    "ERRORS_UNKNOWNUSER", 
    "ERRORS_USEROFFLINE", 
    "ERRORS_VEHICLEBROKENORLOCKED", 
    "FRIENDSHIP_NOTE_APPROVED", 
    "FRIENDSHIP_NOTE_CANCELED", 
    "FRIENDSHIP_NOTE_MAXROSTER", 
    "FRIENDSHIP_NOTE_NOTCONNECTED", 
    "FRIENDSHIP_NOTE_PROCESS", 
    "FRIENDSHIP_REQUEST_TEXT", 
    "GUI_BUTTONS_ACCEPT", 
    "GUI_BUTTONS_CANCEL", 
    "GUI_BUTTONS_REJECT", 
    "GUI_BUTTONS_SEND", 
    "GUI_LABELS_ADDITIONALTEXT", 
    "GUI_LABELS_INVITETEXT", 
    "GUI_LABELS_RECEIVER", 
    "GUI_TITLES_BARTER", 
    "GUI_TITLES_CLAN", 
    "GUI_TITLES_INVITE", 
    "GUI_TITLES_RECEIVEDINVITES", 
    "INVITES_COMMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PERMANENTLY_QUEUE_WINBACK", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_BATTLE_ROYALE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_CLAN", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_COMP7_LIGHT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EPIC", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EPIC_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EVENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_E_SPORT_COMMON", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FALLOUT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FORT_BATTLE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FORT_COMMON", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_MAPBOX", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_RTS_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_SORTIE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_SQUAD", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_STRONGHOLD", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TRAINING_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_UNIT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_BATTLE_ROYALE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_COMP7_LIGHT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_EPIC", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_EVENT_BATTLES", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_MAPBOX", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_MAPS_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_RANDOMS", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_RANKED", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_WINBACK", 
    "INVITES_NOTE_LEAVE_PERMANENTLY_QUEUE_WINBACK", 
    "INVITES_NOTE_LEAVE_PREBATTLE_BATTLE_ROYALE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_CLAN", 
    "INVITES_NOTE_LEAVE_PREBATTLE_COMP7", 
    "INVITES_NOTE_LEAVE_PREBATTLE_COMP7_LIGHT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EPIC", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EPIC_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EVENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_E_SPORT_COMMON", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FALLOUT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FORT_BATTLE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FORT_COMMON", 
    "INVITES_NOTE_LEAVE_PREBATTLE_MAPBOX", 
    "INVITES_NOTE_LEAVE_PREBATTLE_RTS_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_SORTIE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_SQUAD", 
    "INVITES_NOTE_LEAVE_PREBATTLE_STRONGHOLD", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TRAINING_COMP7", 
    "INVITES_NOTE_LEAVE_PREBATTLE_UNIT", 
    "INVITES_NOTE_LEAVE_QUEUE_BATTLE_ROYALE", 
    "INVITES_NOTE_LEAVE_QUEUE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_QUEUE_COMP7", 
    "INVITES_NOTE_LEAVE_QUEUE_COMP7_LIGHT", 
    "INVITES_NOTE_LEAVE_QUEUE_EPIC", 
    "INVITES_NOTE_LEAVE_QUEUE_EVENT_BATTLES", 
    "INVITES_NOTE_LEAVE_QUEUE_MAPBOX", 
    "INVITES_NOTE_LEAVE_QUEUE_MAPS_TRAINING", 
    "INVITES_NOTE_LEAVE_QUEUE_RANDOMS", 
    "INVITES_NOTE_LEAVE_QUEUE_RANKED", 
    "INVITES_NOTE_LEAVE_QUEUE_WINBACK", 
    "INVITES_NOTE_SERVERSELECTIONISREMEMBERED", 
    "INVITES_NOTE_SERVER_CHANGE", 
    "INVITES_PREBATTLE_ACCEPTNOTALLOWED_OTHERPERIPHERY", 
    "INVITES_PREBATTLE_ACCEPTNOTALLOWED_UNDEFINEDPERIPHERY", 
    "INVITES_PREBATTLE_ALREADYJOINED_BATTLE_ROYALE", 
    "INVITES_PREBATTLE_ALREADYJOINED_CLAN", 
    "INVITES_PREBATTLE_ALREADYJOINED_EPIC_TRAINING", 
    "INVITES_PREBATTLE_ALREADYJOINED_FALLOUT", 
    "INVITES_PREBATTLE_ALREADYJOINED_MAPBOX", 
    "INVITES_PREBATTLE_ALREADYJOINED_SORTIE", 
    "INVITES_PREBATTLE_ALREADYJOINED_SQUAD", 
    "INVITES_PREBATTLE_ALREADYJOINED_TOURNAMENT", 
    "INVITES_PREBATTLE_ALREADYJOINED_TRAINING", 
    "INVITES_PREBATTLE_ALREADYJOINED_TRAINING_COMP7", 
    "INVITES_PREBATTLE_ALREADYJOINED_UNIT", 
    "INVITES_STATE_ACCEPTED", 
    "INVITES_STATE_DECLINED", 
    "INVITES_STATE_ERROR", 
    "INVITES_STATE_EXPIRED", 
    "INVITES_STATE_REVOKED", 
    "INVITES_TEXT_BATTLE_ROYALE", 
    "INVITES_TEXT_COMP7", 
    "INVITES_TEXT_COMP7_LIGHT", 
    "INVITES_TEXT_CREATORNAME", 
    "INVITES_TEXT_EPIC", 
    "INVITES_TEXT_EPIC_TRAINING", 
    "INVITES_TEXT_EVENT", 
    "INVITES_TEXT_FALLOUT", 
    "INVITES_TEXT_FALLOUT_FALLOUT_CLASSIC", 
    "INVITES_TEXT_FALLOUT_FALLOUT_MULTITEAM", 
    "INVITES_TEXT_FORT_BATTLE", 
    "INVITES_TEXT_FORT_DEFENCE", 
    "INVITES_TEXT_FORT_DIRECTION", 
    "INVITES_TEXT_FORT_OFFENCE", 
    "INVITES_TEXT_MAPBOX", 
    "INVITES_TEXT_MAPS_TRAINING", 
    "INVITES_TEXT_SORTIE", 
    "INVITES_TEXT_SQUAD", 
    "INVITES_TEXT_STRONGHOLD", 
    "INVITES_TEXT_TRAINING", 
    "INVITES_TEXT_UNIT", 
    "INVITES_WARNING_ANONYMIZED", 
    "STRONGHOLD_INVITE_SENDINVITETOUSERNAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getExtraCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getTxtString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx.getDatabaseIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_SendInvitesWindow__onTreeListStateChanged", 
    "_SendInvitesWindow__onUserDataChanged", 
    "_SendInvitesWindow__onUserStatusUpdated", 
    "_dispose", 
    "_finiCooldown", 
    "_getTitle", 
    "_handleSetCoolDown", 
    "_initCooldown", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "getAllAvailableContacts", 
    "onWindowClose", 
    "prbDispatcher", 
    "prbEntity", 
    "pyTree", 
    "sendInvites", 
    "setOnlineFlag", 
    "showError", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
    "messenger.proto.interfaces.ISearchHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onTreeListStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isEmpty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._finiCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._handleSetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._initCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.getAllAvailableContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.pyTree

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.sendInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.setOnlineFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.showError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrongholdSendInvitesWindow__sendInvitesCallback", 
    "sendInvites"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow._StrongholdSendInvitesWindow__sendInvitesCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow.sendInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper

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

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow - **INHERITS** -> gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow._StrongholdSendInvitesWindow__sendInvitesCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.StrongholdSendInvitesWindow.sendInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx.getDatabaseIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesExternalBattleUnitCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **INHERITS** -> messenger.proto.interfaces.ISearchHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.setOnlineFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.showError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._initCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._finiCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.sendInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.pyTree (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onTreeListStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow.getAllAvailableContacts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.SendInvitesWindow._handleSetCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.INVITES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response - **INHERITS** -> gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.isSuccess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getExtraCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getTxtString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getHeaders (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.StrongholdSendInvitesWindow.Response.getData (Runtime class dictionary)