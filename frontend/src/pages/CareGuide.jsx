// pages/CareGuide.jsx — Comprehensive, evidence-based agronomic plant care guide
import React, { useState, useEffect } from "react";
import {
  ArrowLeft,
  Volume2,
  AlertTriangle,
  Sun,
  Droplets,
  Layers,
  Sparkles,
  Wheat,
  ShieldCheck,
  Calendar,
  BookOpen,
  Loader2,
} from "lucide-react";
import { useLanguage } from "../context/LanguageContext";
import { getCareGuide, speakText } from "../services/api";

const SECTION_ICONS = {
  sunlight_climate: Sun,
  watering_drainage: Droplets,
  soil_preparation: Layers,
  trellising_support: Sparkles,
  fertilizer_schedule: Wheat,
  weed_hygiene: ShieldCheck,
  pest_disease_prevention: ShieldCheck,
  routine_schedule: Calendar,
  references: BookOpen,
};

export default function CareGuide({ onBack }) {
  const { t, lang } = useLanguage();
  const [guideData, setGuideData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let isMounted = true;
    async function fetchGuide() {
      setLoading(true);
      setError(null);
      try {
        const data = await getCareGuide(lang);
        if (isMounted) setGuideData(data);
      } catch (err) {
        if (isMounted) setError(err.message || t("errNetwork"));
      } finally {
        if (isMounted) setLoading(false);
      }
    }
    fetchGuide();
    return () => {
      isMounted = false;
    };
  }, [lang, t]);

  function handleSpeak() {
    if (!guideData) return;
    const title = guideData.title || "";
    const subtitle = guideData.subtitle || "";
    const warning = guideData.toxicity_alert?.content || "";
    speakText(`${title}. ${subtitle}. ${warning}`, lang);
  }

  if (loading) {
    return (
      <main className="page">
        <button className="page-back-btn" onClick={onBack} aria-label={t("back")}>
          <ArrowLeft size={20} /><span>{t("back")}</span>
        </button>
        <div className="center-loader">
          <Loader2 size={36} className="spin" style={{ color: "var(--color-primary)" }} />
        </div>
      </main>
    );
  }

  if (error) {
    return (
      <main className="page">
        <button className="page-back-btn" onClick={onBack} aria-label={t("back")}>
          <ArrowLeft size={20} /><span>{t("back")}</span>
        </button>
        <div className="error-box" role="alert">
          <span className="error-icon" aria-hidden="true">⚠️</span>
          <span>{error}</span>
        </div>
      </main>
    );
  }

  return (
    <main className="page care-guide-page">
      <button className="page-back-btn" onClick={onBack} aria-label={t("back")}>
        <ArrowLeft size={20} /><span>{t("back")}</span>
      </button>

      <div className="page-header" style={{ marginBottom: "1rem" }}>
        <h1 className="page-title">{guideData?.title}</h1>
        <p className="page-subtext">{guideData?.subtitle}</p>
      </div>

      <button className="speak-btn" onClick={handleSpeak} aria-label={t("speakResult")}>
        <Volume2 size={20} /><span className="speak-label">{t("speakResult")}</span>
      </button>

      {/* Critical Toxicity Warning Alert */}
      {guideData?.toxicity_alert && (
        <section
          className="rec-section"
          style={{
            background: "#fef2f2",
            border: "2px solid #ef4444",
            borderRadius: "var(--radius-md)",
            padding: "1rem",
            marginBottom: "1.25rem",
          }}
          aria-label="Toxicity Warning"
        >
          <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.5rem" }}>
            <AlertTriangle size={24} style={{ color: "#dc2626", flexShrink: 0 }} />
            <h2 style={{ fontSize: "1rem", fontWeight: "700", color: "#991b1b", margin: 0 }}>
              {guideData.toxicity_alert.title}
            </h2>
          </div>
          <p style={{ fontSize: "0.875rem", lineHeight: "1.5", color: "#7f1d1d", margin: 0 }}>
            {guideData.toxicity_alert.content}
          </p>
        </section>
      )}

      {/* Agronomic Guide Sections */}
      <div className="care-sections-list" style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
        {guideData?.sections?.map((section) => {
          const Icon = SECTION_ICONS[section.id] || BookOpen;
          return (
            <section
              key={section.id}
              className="rec-section"
              style={{
                background: "var(--color-surface)",
                border: "1px solid var(--color-border)",
                borderRadius: "var(--radius-md)",
                padding: "1rem",
                boxShadow: "0 1px 3px rgba(0,0,0,0.04)",
              }}
            >
              <div className="rec-section-header" style={{ marginBottom: "0.75rem" }}>
                <Icon size={22} className="rec-icon" style={{ color: "var(--color-primary)" }} />
                <h2 className="rec-section-title" style={{ fontSize: "1rem", color: "var(--color-text)" }}>
                  {section.title}
                </h2>
              </div>
              <ul className="rec-list" style={{ paddingLeft: "0", listStyle: "none" }}>
                {section.points?.map((pt, idx) => (
                  <li
                    key={idx}
                    className="rec-list-item"
                    style={{
                      display: "flex",
                      alignItems: "flex-start",
                      gap: "0.5rem",
                      fontSize: "0.875rem",
                      lineHeight: "1.5",
                      marginBottom: "0.5rem",
                    }}
                  >
                    <span style={{ color: "var(--color-primary)", fontWeight: "bold" }}>•</span>
                    <span>{pt}</span>
                  </li>
                ))}
              </ul>
            </section>
          );
        })}
      </div>

      <div style={{ marginTop: "1.5rem", marginBottom: "2rem" }}>
        <button className="btn btn--primary btn--full" onClick={onBack}>
          <ArrowLeft size={18} />
          <span>{t("recBackBtn")}</span>
        </button>
      </div>
    </main>
  );
}
