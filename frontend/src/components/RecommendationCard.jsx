import React, { useState, useEffect } from "react";
import { Volume2, Sprout, FlaskConical, Eye, ShieldAlert, Sparkles, Wheat, HeartHandshake, BookOpen } from "lucide-react";
import { useLanguage } from "../context/LanguageContext";
import { speakText, getTreatment } from "../services/api";

/**
 * Props:
 *   result - { disease, severity, confidence, recommendations, recommendation: { actions[], treatment[] }, treatment_details, confidence_warning }
 *   onBack() - return to previous view
 *   onNewCheck() - start a new crop scan
 *   onViewCareGuide() - open the comprehensive care guide
 */
export default function RecommendationCard({ result, onBack, onNewCheck, onViewCareGuide }) {
  const { t, lang } = useLanguage();
  const [treatmentDetails, setTreatmentDetails] = useState(result?.treatment_details || null);

  useEffect(() => {
    // If disease is present, query treatment endpoint to ensure bilingual freshness upon language switch
    if (result?.disease) {
      getTreatment(result.disease, result.severity, result.confidence, lang)
        .then((data) => {
          if (data) {
            setTreatmentDetails(data);
          }
        })
        .catch(() => {});
    }
  }, [result?.disease, result?.severity, result?.confidence, lang]);

  // Extract sections with fallback to legacy recommendation lists
  const details = treatmentDetails || result?.treatment_details;
  const flatRecs = result?.recommendations || [];
  const actions = result?.recommendation?.actions?.length ? result.recommendation.actions : flatRecs;
  const bestTreatment = details?.best_treatment?.length
    ? details.best_treatment
    : (result?.recommendation?.treatment || []);
  const organicRemedies = details?.organic_remedies || [];
  const chemicalTreatment = details?.chemical_treatment || [];
  const fertilizerGuidance = details?.fertilizer_guidance || [];
  const fertilizerDosageNote = details?.fertilizer_dosage_note || "";
  const recoveryTips = details?.recovery_tips || [];
  const safetyPrecautions = details?.safety_precautions || [];
  const confidenceWarning = details?.confidence_warning || result?.confidence_warning;

  function handleSpeak() {
    const speechParts = [t("recTitle")];
    if (actions.length) speechParts.push(actions.join(". "));
    if (bestTreatment.length) speechParts.push(`${t("recTreatment")}: ${bestTreatment.join(". ")}`);
    if (organicRemedies.length) speechParts.push(`${t("recOrganicRemedies")}: ${organicRemedies.join(". ")}`);
    speechParts.push(`${t("recMonitor")}. ${t("recMonitorText")}`);
    speakText(speechParts.join(". "), lang);
  }

  return (
    <div className="rec-card">
      <button className="speak-btn" onClick={handleSpeak} aria-label={t("speakResult")}>
        <Volume2 size={20} /><span className="speak-label">{t("speakResult")}</span>
      </button>

      {/* Low-confidence diagnostic warning */}
      {confidenceWarning && (
        <div className="error-box" style={{ background: "#fffbeb", borderColor: "#fef3c7", color: "#92400e", marginBottom: "1rem" }} role="alert">
          <ShieldAlert size={20} className="shrink-0" style={{ color: "#d97706" }} />
          <span style={{ fontSize: "0.875rem", lineHeight: "1.4" }}>{confidenceWarning}</span>
        </div>
      )}

      {/* Primary Actions / What to do */}
      {actions.length > 0 && (
        <section className="rec-section">
          <div className="rec-section-header">
            <Sprout size={22} className="rec-icon" />
            <h2 className="rec-section-title">{t("recWhatToDo")}</h2>
          </div>
          <ul className="rec-list">
            {actions.map((action, idx) => (
              <li key={idx} className="rec-list-item">
                <span className="rec-bullet" aria-hidden="true">•</span>
                <span>{action}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* Evidence-Based Agronomic Treatment */}
      {bestTreatment.length > 0 && (
        <section className="rec-section">
          <div className="rec-section-header">
            <FlaskConical size={22} className="rec-icon" />
            <h2 className="rec-section-title">{t("recTreatment")}</h2>
          </div>
          <ul className="rec-list">
            {bestTreatment.map((item, idx) => (
              <li key={idx} className="rec-list-item">
                <span className="rec-bullet" aria-hidden="true">•</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* Organic & Biological Remedies */}
      {organicRemedies.length > 0 && (
        <section className="rec-section">
          <div className="rec-section-header">
            <Sparkles size={22} className="rec-icon" style={{ color: "#16a34a" }} />
            <h2 className="rec-section-title">{t("recOrganicRemedies")}</h2>
          </div>
          <ul className="rec-list">
            {organicRemedies.map((item, idx) => (
              <li key={idx} className="rec-list-item">
                <span className="rec-bullet" aria-hidden="true" style={{ color: "#16a34a" }}>🌱</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* Chemical Treatment Options */}
      {chemicalTreatment.length > 0 && (
        <section className="rec-section">
          <div className="rec-section-header">
            <FlaskConical size={22} className="rec-icon" style={{ color: "#2563eb" }} />
            <h2 className="rec-section-title">{t("recChemicalTreatment")}</h2>
          </div>
          <ul className="rec-list">
            {chemicalTreatment.map((item, idx) => (
              <li key={idx} className="rec-list-item">
                <span className="rec-bullet" aria-hidden="true" style={{ color: "#2563eb" }}>🧪</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* Fertilizer & Nutrition Guidance */}
      {fertilizerGuidance.length > 0 && (
        <section className="rec-section">
          <div className="rec-section-header">
            <Wheat size={22} className="rec-icon" style={{ color: "#d97706" }} />
            <h2 className="rec-section-title">{t("recFertilizerGuidance")}</h2>
          </div>
          <ul className="rec-list">
            {fertilizerGuidance.map((item, idx) => (
              <li key={idx} className="rec-list-item">
                <span className="rec-bullet" aria-hidden="true" style={{ color: "#d97706" }}>🌾</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
          {fertilizerDosageNote && (
            <p style={{ marginTop: "0.5rem", fontSize: "0.85rem", fontStyle: "italic", color: "#64748b" }}>
              💡 {fertilizerDosageNote}
            </p>
          )}
        </section>
      )}

      {/* Recovery & Vine Hygiene Tips */}
      {recoveryTips.length > 0 && (
        <section className="rec-section">
          <div className="rec-section-header">
            <HeartHandshake size={22} className="rec-icon" style={{ color: "#059669" }} />
            <h2 className="rec-section-title">{t("recRecoveryTips")}</h2>
          </div>
          <ul className="rec-list">
            {recoveryTips.map((item, idx) => (
              <li key={idx} className="rec-list-item">
                <span className="rec-bullet" aria-hidden="true" style={{ color: "#059669" }}>🌿</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* Safety Precautions & Toxicity Warning */}
      {safetyPrecautions.length > 0 && (
        <section className="rec-section" style={{ borderLeft: "3px solid #dc2626", paddingLeft: "0.75rem" }}>
          <div className="rec-section-header">
            <ShieldAlert size={22} className="rec-icon" style={{ color: "#dc2626" }} />
            <h2 className="rec-section-title" style={{ color: "#b91c1c" }}>{t("recSafetyPrecautions")}</h2>
          </div>
          <ul className="rec-list">
            {safetyPrecautions.map((item, idx) => (
              <li key={idx} className="rec-list-item">
                <span className="rec-bullet" aria-hidden="true" style={{ color: "#dc2626" }}>⚠️</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {/* Monitoring Routine */}
      <section className="rec-section">
        <div className="rec-section-header">
          <Eye size={22} className="rec-icon" />
          <h2 className="rec-section-title">{t("recMonitor")}</h2>
        </div>
        <p className="rec-monitor-text">{t("recMonitorText")}</p>
      </section>

      {/* Full Plant Care Guide shortcut button */}
      {onViewCareGuide && (
        <button
          className="btn btn--secondary btn--full"
          style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: "0.5rem", marginTop: "0.5rem" }}
          onClick={onViewCareGuide}
        >
          <BookOpen size={18} />
          <span>{t("careGuideBtn")}</span>
        </button>
      )}

      <div className="rec-actions">
        <button className="btn btn--ghost btn--full" onClick={onBack}>{t("recBackBtn")}</button>
        <button className="btn btn--primary btn--full" onClick={onNewCheck}>{t("recNewCheck")}</button>
      </div>
    </div>
  );
}
