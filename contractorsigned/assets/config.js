// ContractorSigned: owner-editable settings. This is the ONLY file to edit for links and IDs.
window.AB_CONFIG = {
  scheduler: "iclosed",
  // iClosed: the event link (the data-url value of the event's inline embed code). Empty = the booking page shows a placeholder.
  iclosedUrl: "https://app.iclosed.io/e/contractorsigned/cs-discovery-call",
  // GoHighLevel inbound webhook URL. Empty = nothing is saved anywhere (preview).
  ghlWebhookUrl: "https://services.leadconnectorhq.com/hooks/OlHSy0ie2GEU9CN03QfE/webhook-trigger/I05KdkVaH5ozF8MQnqc8",
  // Optional: a separate webhook for the contact page. Empty = the contact page does not send and shows the email address instead. Never the quiz webhook: that would start lead follow-up.
  contactWebhookUrl: "",
  // Safety net: every quiz, booking and contact record is also sent here (a Make webhook that adds a row to the Google Sheet "ContractorSigned - Site Form Backup").
  backupWebhookUrl: "https://hook.eu2.make.com/pd0d7a5uxtq1a3rkn1acy392sb6fgpbo",
  funnelEntry: "Quiz Funnel",
  // Tracking: the Meta pixel is on (PageView on the home page, Lead and Schedule on the booking page for qualified leads only).
  googleTagId: "", googleAdsConversion: "", gtmId: "", metaPixelLeadId: "", metaPixelId: "1446221323631843",
  linkedinPartnerId: "", linkedinQualifiedConversionId: "", leadsyPid: "",
  eventName: "Intro call",
  eventLength: "20 min",
  email: "info@contractorsigned.com",
  entity: "De Jesus Ventures LLC",
  city: "Boca Raton, FL",
  phone: ""
};
