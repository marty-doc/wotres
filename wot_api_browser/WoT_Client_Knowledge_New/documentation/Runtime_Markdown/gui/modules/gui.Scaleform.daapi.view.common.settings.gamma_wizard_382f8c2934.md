# gui.Scaleform.daapi.view.common.settings.gamma_wizard

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.settings.gamma_wizard
- **Objects:** 28
- **Updated:** 2026-12-02 11:00:56

## Objects

### gui.Scaleform.daapi.view.common.settings.gamma_wizard

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GammaWizardView", 
    "GammaWizardViewMeta", 
    "LayerVisibilityMixin", 
    "SETTINGS", 
    "absolute_import", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_VALUE", 
    "MAX_VALUE", 
    "MIN_VALUE", 
    "_GammaWizardView__onExternalBackgroundAlphaChange", 
    "_dispose", 
    "_populate", 
    "onApply", 
    "onChangeGamma", 
    "onClose", 
    "onReset", 
    "updateTexture"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin", 
    "gui.Scaleform.daapi.view.meta.GammaWizardViewMeta.GammaWizardViewMeta"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._GammaWizardView__onExternalBackgroundAlphaChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onApply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onChangeGamma

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.updateTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_initDataS", 
    "onApply", 
    "onChangeGamma", 
    "onClose", 
    "onReset", 
    "updateTexture"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.as_initDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onApply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onChangeGamma

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.updateTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 820, 
  "attribute_names": [
    "AIM_ARMORFLASHLIGHT_COLORSCHEMAS", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_ENABLED_LABEL", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_FILL_LABEL", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN1", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN2", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN3", 
    "AIM_ARMORFLASHLIGHT_OPACITY", 
    "AIM_ARMORFLASHLIGHT_PERFORMANCEIMPACT", 
    "AIM_ARMORFLASHLIGHT_RESOLUTIONSCALING", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_HIGH", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_LOW", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_MEDIUM", 
    "AIM_CASSETTE", 
    "AIM_CENTRALTAG", 
    "AIM_CENTRALTAG_TYPE0", 
    "AIM_CENTRALTAG_TYPE1", 
    "AIM_CENTRALTAG_TYPE10", 
    "AIM_CENTRALTAG_TYPE11", 
    "AIM_CENTRALTAG_TYPE12", 
    "AIM_CENTRALTAG_TYPE13", 
    "AIM_CENTRALTAG_TYPE2", 
    "AIM_CENTRALTAG_TYPE3", 
    "AIM_CENTRALTAG_TYPE4", 
    "AIM_CENTRALTAG_TYPE5", 
    "AIM_CENTRALTAG_TYPE6", 
    "AIM_CENTRALTAG_TYPE7", 
    "AIM_CENTRALTAG_TYPE8", 
    "AIM_CENTRALTAG_TYPE9", 
    "AIM_CONDITION", 
    "AIM_GUNTAG", 
    "AIM_GUNTAG_TYPE0", 
    "AIM_GUNTAG_TYPE1", 
    "AIM_GUNTAG_TYPE10", 
    "AIM_GUNTAG_TYPE11", 
    "AIM_GUNTAG_TYPE12", 
    "AIM_GUNTAG_TYPE13", 
    "AIM_GUNTAG_TYPE14", 
    "AIM_GUNTAG_TYPE2", 
    "AIM_GUNTAG_TYPE3", 
    "AIM_GUNTAG_TYPE4", 
    "AIM_GUNTAG_TYPE5", 
    "AIM_GUNTAG_TYPE6", 
    "AIM_GUNTAG_TYPE7", 
    "AIM_GUNTAG_TYPE8", 
    "AIM_GUNTAG_TYPE9", 
    "AIM_MIXING", 
    "AIM_MIXING_TYPE0", 
    "AIM_MIXING_TYPE1", 
    "AIM_MIXING_TYPE2", 
    "AIM_MIXING_TYPE3", 
    "AIM_MIXING_TYPE4", 
    "AIM_MIXING_TYPE5", 
    "AIM_MIXING_TYPE6", 
    "AIM_NET", 
    "AIM_NET_TYPE0", 
    "AIM_NET_TYPE1", 
    "AIM_NET_TYPE2", 
    "AIM_NET_TYPE3", 
    "AIM_RELOADER", 
    "AIM_RELOADERTIMER", 
    "AIM_SPG_AIMENTRANCEMODE", 
    "AIM_SPG_AIMENTRANCEMODE_LAST", 
    "AIM_SPG_AIMENTRANCEMODE_STRATEGIC", 
    "AIM_SPG_AIMENTRANCEMODE_TRAJECTORY", 
    "AIM_SPG_AUTOCHANGEAIMMODE", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_BODY", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_HEADER", 
    "AIM_SPG_SCROLLSMOOTHINGENABLED", 
    "AIM_SPG_SHOTSRESULTINDICATOR", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_BODY", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSCALEWIDGET", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_BODY", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSTRATEGICCAMMODE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_ALT", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_BASE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_BODY", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_HEADER", 
    "AIM_X2", 
    "AIM_ZOOMINDICATOR", 
    "ALTERNATIVEVOICES_LABELS", 
    "ALTERNATIVEVOICES_LABELS_VOICEBATTLE", 
    "APPLY_BUTTON", 
    "AUTODETECTBUTTON", 
    "AUTODETECTBUTTON_DESCRIPTION", 
    "BATTLECOMM_ENABLECOMMENDATIONS", 
    "BATTLECOMM_SHOWCALLOUTMESSAGES", 
    "BATTLECOMM_SHOWCOMMINPLAYERLIST", 
    "BATTLECOMM_SHOWLOCATIONMARKERS", 
    "BATTLECOMM_SHOWMARKERS", 
    "BATTLECOMM_SHOWSTICKYMARKERS", 
    "BORDERLESSSIZE", 
    "BORDERLESSSIZE_DESCRIPTION", 
    "CANCEL_BUTTON", 
    "CHAT_CENSORSHIPMESSAGES", 
    "CHAT_CHATCONTACTSLISTONLY", 
    "CHAT_DISABLEBATTLECHAT", 
    "CHAT_ENABLESTORECHANNELSWINDOWS", 
    "CHAT_ENABLESTOREMANAGEMENTWINDOWS", 
    "CHAT_INVITESFROMFRIENDSONLY", 
    "CHAT_RECEIVECLANINVITESNOTIFICATIONS", 
    "CHAT_RECEIVEFRIENDSHIPREQUEST", 
    "CHAT_RECEIVEINVITESINBATTLE", 
    "CHAT_REMOVESPAM", 
    "CHAT_SHOWDATEMESSAGE", 
    "CHAT_SHOWJOINLEAVEMESSAGES", 
    "CHAT_SHOWTIMEMESSAGE", 
    "COLORCORRECTION", 
    "COLORCORRECTIONBTN_LABEL", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_BRIGHTNESS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_CONTRAST", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_SATURATION", 
    "COLORSETTINGS_TAB_DEFAULT", 
    "COLORSETTINGS_TAB_FILTERS", 
    "COLORSETTINGS_TAB_FILTERS_INTENSITY", 
    "COLORSETTINGS_VIEW_AFTER", 
    "COLORSETTINGS_VIEW_BEFORE", 
    "COLORSETTINGS_VIEW_CLOSEBTN", 
    "COLORSETTINGS_VIEW_DESCRIPTION", 
    "COLORSETTINGS_VIEW_HEADER", 
    "COLORSETTINGS_VIEW_RESETBTN", 
    "COLORSETTINGS_VIEW_SUBTITLE", 
    "CURSORTITLE", 
    "CURSOR_ARCADETITLE", 
    "CURSOR_ARMORFLASHLIGHT", 
    "CURSOR_ARTYTITLE", 
    "CURSOR_CONTOURIMPENETRABLEZONE", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURLABEL", 
    "CURSOR_CONTOURPENETRABLEZONE", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURTITLE", 
    "CURSOR_CONTOUR_TYPE0", 
    "CURSOR_CONTOUR_TYPE0_TOOLTIP", 
    "CURSOR_CONTOUR_TYPE1", 
    "CURSOR_CONTOUR_TYPE1_TOOLTIP", 
    "CURSOR_OVERLAPCONTOUR", 
    "CURSOR_OVERLAPCONTOURLABEL", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_ATTENTION", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_BODY", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_HEADER", 
    "CURSOR_SERVERAIM", 
    "CURSOR_SNIPPERTITLE", 
    "CUSTOM_AA_MODE", 
    "CUSTOM_AA_MODE_DESCRIPTION", 
    "DEFAULTBTN", 
    "DEFAULTNAMEPREFIX", 
    "DRR_AUTOSCALER_ENABLED", 
    "DRR_AUTOSCALER_ENABLED_DESCRIPTION", 
    "DYNAMICCAMERA", 
    "DYNAMICFOV", 
    "DYNAMICFOV_DESCRIPTION", 
    "DYNAMICRENDERER", 
    "DYNAMICRENDERER_DESCRIPTION", 
    "EDGEDETECTAA", 
    "EFFECTS_QUALITY", 
    "EFFECTS_QUALITY_DESCRIPTION", 
    "FAR_PLANE", 
    "FAR_PLANE_DESCRIPTION", 
    "FEEDBACK", 
    "FEEDBACK_TAB_BATTLEBORDERMAP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ALLSITUATIONALPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ASSISTSTUN", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTURE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTUREDROP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BLOCKEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYBURNING", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYCRITICALHIT", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTION", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTIONDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYHPDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYKILL", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYRAMATTACK", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYTRACKDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_EVENTNAME", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDCRITS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_SHOWINBATTLE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_VEHICLEINFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_WORLDCOLLISION", 
    "FEEDBACK_TAB_BATTLEEVENTS_INFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_BATTLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_CREWPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_INFORMATION", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_NEGATIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_POSITIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_VISIBLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BORDERMAP_HIDEBORDERWARNING", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALT", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYS", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYSHIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_HIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_LABEL", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_DOTTED", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_HIDE", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_LABEL", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_WALL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_ALLYLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKDAMAGECOUNTTF", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKEDLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKEDVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_CRITLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_CRITVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGELABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGEMODULE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGEVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_ANIMATION", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_DAMAGE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_DYNAMICINDICATOR", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_TANKNAME", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_ALL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_SHOWALLIES", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_SHOWCRITS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_WITHOUTCRIT", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPELABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPE_EXTENDED", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPE_STANDARD", 
    "FEEDBACK_TAB_DAMAGELOGPANEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_ASSISTSTUN", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_BLOCKEDDAMAGE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DAMAGEASSIST", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DAMAGEDONE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILSLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_ALWAYS", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_BYALT", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_HIDE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONSLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONS_BOTTOM", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONS_TOPBOTTOM", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_BOTH", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_EVENTTYPESLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_NEGATIVE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_POSITIVE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE4", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE4", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SCREENALERT", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYASSIST", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYASSISTSTUN", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYBLOCK", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYDAMAGE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE4", 
    "FEEDBACK_TAB_DETAILSINFOBLOCK", 
    "FEEDBACK_TAB_EVENTSINFO", 
    "FEEDBACK_TAB_QUESTSPROGRESS", 
    "FEEDBACK_TAB_QUESTSPROGRESS_BATTLESCORELABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_CONDITIONSLABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_ENABLETIERGROUPING", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPBAR", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPDIFFERENCE", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPVALUES", 
    "FEEDBACK_TAB_QUESTSPROGRESS_STANDARDCONDITIONS_SHOWALL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_STANDARDCONDITIONS_SHOWPROGRESS", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPELABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_ALTERNATIVE", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_HIDDEN", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_STANDARD", 
    "FEEDBACK_TAB_RIBBONS_ARMORVALUE", 
    "FEEDBACK_TAB_RIBBONS_ASSISTSPOTVALUE", 
    "FEEDBACK_TAB_RIBBONS_ASSISTSTUN", 
    "FEEDBACK_TAB_RIBBONS_ASSISTTRACKVALUE", 
    "FEEDBACK_TAB_RIBBONS_BURNVALUE", 
    "FEEDBACK_TAB_RIBBONS_CAPTUREVALUE", 
    "FEEDBACK_TAB_RIBBONS_CRITVALUE", 
    "FEEDBACK_TAB_RIBBONS_DAMAGEVALUE", 
    "FEEDBACK_TAB_RIBBONS_DEFENCEVALUE", 
    "FEEDBACK_TAB_RIBBONS_RAMVALUE", 
    "FEEDBACK_TAB_RIBBONS_VISIBLEITEMSCOUNT", 
    "FLORA_QUALITY", 
    "FLORA_QUALITY_DESCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.getGraphicsSettingsOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_acoustictype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_physicsquality_options

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS"
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_sounddevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_sounddevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.getGraphicsSettingsOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_physicsquality_options (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_acoustictype (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **INHERITS** -> gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **INHERITS** -> gui.Scaleform.daapi.view.meta.GammaWizardViewMeta.GammaWizardViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onChangeGamma (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.updateTexture (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._GammaWizardView__onExternalBackgroundAlphaChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onChangeGamma (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.as_initDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.updateTexture (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard - **IMPORTS** -> BigWorld (Runtime module namespace reference)