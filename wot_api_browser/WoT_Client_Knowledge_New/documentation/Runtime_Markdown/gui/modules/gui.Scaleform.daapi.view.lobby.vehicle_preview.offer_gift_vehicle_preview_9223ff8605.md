# gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview
- **Objects:** 127
- **Updated:** 2026-12-02 11:02:33

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/offer_gift_vehicle_preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "OfferGiftVehiclePreview", 
    "R", 
    "RENT_VALUE_DESCR_BY_TYPE", 
    "RentType", 
    "STORAGE_CONSTANTS", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclePreview", 
    "_logger", 
    "absolute_import", 
    "addBuiltInEquipment", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "formatters", 
    "g_currentPreviewVehicle", 
    "getDataOneVehicle", 
    "logging", 
    "partial", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemPackEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemPackEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.compensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.iconSource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_OfferGiftVehiclePreview__getCrewItemPackEntry", 
    "_OfferGiftVehiclePreview__lobbyContext", 
    "_OfferGiftVehiclePreview__offersProvider", 
    "_OfferGiftVehiclePreview__onOffersUpdated", 
    "_OfferGiftVehiclePreview__onServerSettingsChange", 
    "_dispose", 
    "_generateItemsPack", 
    "_getButtonLabel", 
    "_getBuyingPanelData", 
    "_getPreviewDescription", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__getCrewItemPackEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._generateItemsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getBuyingPanelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getPreviewDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onInventoryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctxEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onInventoryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onCompareClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onOpenInfoTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setTopPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.addBuiltInEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packItems, itemsCache, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.getDataOneVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsPack, vehicle, vehicleGroupId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.partial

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

- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._generateItemsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__getCrewItemPackEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._OfferGiftVehiclePreview__onOffersUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.OfferGiftVehiclePreview._getPreviewDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **IMPORTS** -> gui.shared.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **IMPORTS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.description (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.extra (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.title (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.compensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackEntry.groupID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.offer_gift_vehicle_preview - **IMPORTS** -> typing (Runtime module namespace reference)