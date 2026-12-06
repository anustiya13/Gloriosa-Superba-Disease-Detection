// components/ImageUploader.jsx
import React, { useRef, useState } from "react";
import { Camera, ImageUp } from "lucide-react";
import { useLanguage } from "../context/LanguageContext";
import CameraCaptureModal from "./CameraCaptureModal";

/**
 * Image upload/capture selector.
 * Shows two large buttons: Take Photo and Upload Photo.
 *
 * Props:
 *   onImageSelected(file: File, previewUrl: string) - called when user picks an image
 */
export default function ImageUploader({ onImageSelected }) {
  const { t } = useLanguage();
  const fileInputRef = useRef(null);
  const cameraInputRef = useRef(null);
  const [isCameraOpen, setIsCameraOpen] = useState(false);

  function handleFileChange(e) {
    const file = e.target.files?.[0];
    if (!file) return;
    const url = URL.createObjectURL(file);
    onImageSelected(file, url);
    // Reset so the same file can be re-selected if needed
    e.target.value = "";
  }

  function handleTakePhotoClick() {
    // Check if live camera capture is supported via getUserMedia
    if (navigator?.mediaDevices?.getUserMedia) {
      setIsCameraOpen(true);
    } else {
      // Fallback for browsers without WebRTC
      cameraInputRef.current?.click();
    }
  }

  return (
    <div className="uploader">
      {/* ── Take Photo ─────────────────────────────── */}
      <button
        type="button"
        className="uploader-option"
        onClick={handleTakePhotoClick}
        aria-label={t("detectTakePhoto")}
      >
        <div className="uploader-icon">
          <Camera size={36} strokeWidth={1.8} />
        </div>
        <span className="uploader-label">{t("detectTakePhoto")}</span>
      </button>

      {/* ── Upload Photo ────────────────────────────── */}
      <button
        type="button"
        className="uploader-option"
        onClick={() => fileInputRef.current?.click()}
        aria-label={t("detectUploadPhoto")}
      >
        <div className="uploader-icon">
          <ImageUp size={36} strokeWidth={1.8} />
        </div>
        <span className="uploader-label">{t("detectUploadPhoto")}</span>
      </button>

      {/* Interactive Live Camera Modal */}
      <CameraCaptureModal
        isOpen={isCameraOpen}
        onClose={() => setIsCameraOpen(false)}
        onCapture={(file, url) => {
          setIsCameraOpen(false);
          onImageSelected(file, url);
        }}
        onFallbackFile={() => {
          setIsCameraOpen(false);
          fileInputRef.current?.click();
        }}
      />

      {/* Hidden inputs */}
      <input
        ref={cameraInputRef}
        type="file"
        accept="image/*"
        capture="environment"
        onChange={handleFileChange}
        style={{ display: "none" }}
        aria-hidden="true"
      />
      <input
        ref={fileInputRef}
        type="file"
        accept="image/*"
        onChange={handleFileChange}
        style={{ display: "none" }}
        aria-hidden="true"
      />
    </div>
  );
}

