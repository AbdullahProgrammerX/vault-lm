/** App configuration — extend here for env-specific builds later. */
export const CONFIG = {
  api: {
    chat: "/chat",
    health: "/health",
  },
  limits: {
    messageMaxLength: 4000,
  },
  ui: {
    locale: "tr",
  },
};

export const STRINGS = {
  tr: {
    appName: "VaultLM",
    appTagline: "Gizlilik odaklı, self-hosted RAG asistanı",
    placeholder: "Dokümantasyonunuz hakkında bir soru yazın…",
    send: "Gönder",
    sending: "Yanıt hazırlanıyor…",
    emptyTitle: "Size nasıl yardımcı olabilirim?",
    emptyHint: "Yüklediğiniz bilgi tabanındaki konular hakkında soru sorabilirsiniz.",
    sourcesTitle: "Kaynaklar",
    sourcesEmpty: "Bu yanıt için kaynak gösterilmedi.",
    ragActive: "RAG aktif",
    ragInactive: "RAG kapalı",
    errorGeneric: "Bir hata oluştu. Lütfen tekrar deneyin.",
    errorRateLimit: "Çok fazla istek. Bir süre sonra tekrar deneyin.",
    errorNetwork: "Sunucuya ulaşılamıyor. Bağlantınızı kontrol edin.",
    poweredBy: "VaultLM · verileriniz sizin altyapınızda",
    suggested: [
      "Ücretsiz planda kaç proje açabilirim?",
      "Pro plan ne kadar?",
      "SSO hangi planda var?",
      "API rate limit nedir?",
    ],
  },
};
