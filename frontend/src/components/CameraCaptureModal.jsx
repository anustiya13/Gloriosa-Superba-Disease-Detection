// components/CameraCaptureModal.jsx
import React, { useState, useEffect, useRef, useCallback } from "react";
import { X, RefreshCw, Check, RotateCcw, AlertTriangle, Upload } from "lucide-react";
import { useLanguage } from "../context/LanguageContext";

function CameraViewfinder({ onClose, onCapture, onFallbackFile }) {
  const { t } = useLanguage();
  const videoRef = useRef(null);
  const streamRef = useRef(null);

  const [facingMode, setFacingMode] = useState("environment");
  const [capturedBlob, setCapturedBlob] = useState(null);
  const [capturedUrl, setCapturedUrl] = useState(null);
  const [errorType, setErrorType] = useState(null);
  const [isInitializing, setIsInitializing] = useState(true);

  // Stop camera tracks cleanly
  const stopStream = useCallback(() => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach((track) => track.stop());
      streamRef.current = null;
    }
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
  }, []);

  // Start / restart camera stream whenever facingMode changes
  useEffect(() => {
    let isCancelled = false;

    async function initCamera() {
      setIsInitializing(true);
      setErrorType(null);
      stopStream();

      if (!navigator?.mediaDevices?.getUserMedia) {
        if (!isCancelled) {
          setErrorType("generic");
          setIsInitializing(false);
        }
        return;
      }

      try {
        let stream;
        try {
          stream = await navigator.mediaDevices.getUserMedia({
            video: {
              facingMode: { ideal: facingMode },
              width: { ideal: 1920 },
              height: { ideal: 1080 },
            },
            audio: false,
          });
        } catch {
          // Fallback to any camera device on laptop/desktop webcams
          stream = await navigator.mediaDevices.getUserMedia({
            video: true,
            audio: false,
          });
        }

        if (isCancelled) {
          stream.getTracks().forEach((track) => track.stop());
          return;
        }

        streamRef.current = stream;
        if (videoRef.current) {
          videoRef.current.srcObject = stream;
          try {
            await videoRef.current.play();
          } catch {
            // Handled by playsInline & muted
          }
        }
      } catch (err) {
        if (isCancelled) return;
        console.warn("[CameraCaptureModal] Camera initialization error:", err);
        if (err.name === "NotAllowedError" || err.name === "PermissionDeniedError") {
          setErrorType("denied");
        } else if (err.name === "NotFoundError" || err.name === "DevicesNotFoundError") {
          setErrorType("notfound");
        } else {
          setErrorType("generic");
        }
      } finally {
        if (!isCancelled) {
          setIsInitializing(false);
        }
      }
    }

    initCamera();

    return () => {
      isCancelled = true;
      stopStream();
    };
  }, [facingMode, stopStream]);

  // Clean up object URL when unmounting
  useEffect(() => {
    return () => {
      if (capturedUrl) {
        URL.revokeObjectURL(capturedUrl);
      }
    };
  }, [capturedUrl]);

  // Flip camera between environment and user
  function handleFlipCamera() {
    setFacingMode((prev) => (prev === "environment" ? "user" : "environment"));
  }

  // Snap photo from video element
  function handleSnap() {
    const video = videoRef.current;
    if (!video || !video.videoWidth) return;

    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    const ctx = canvas.getContext("2d");

    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    canvas.toBlob(
      (blob) => {
        if (!blob) return;
        const url = URL.createObjectURL(blob);
        setCapturedBlob(blob);
        setCapturedUrl(url);
        stopStream();
      },
      "image/jpeg",
      0.95
    );
  }

  // Retake photo
  function handleRetake() {
    if (capturedUrl) {
      URL.revokeObjectURL(capturedUrl);
    }
    setCapturedBlob(null);
    setCapturedUrl(null);
    startCamera(facingMode);
  }

  // Confirm and use captured photo
  function handleUsePhoto() {
    if (!capturedBlob || !capturedUrl) return;
    const file = new File([capturedBlob], `gloriosa_capture_${Date.now()}.jpg`, {
      type: "image/jpeg",
    });
    onCapture(file, capturedUrl);
  }

  // Handle fallback file upload
  function handleFallback() {
    stopStream();
    onClose();
    if (onFallbackFile) {
      onFallbackFile();
    }
  }

  return (
    <div className="camera-modal-overlay" role="dialog" aria-modal="true" aria-label={t("cameraModalTitle")}>
      <div className="camera-modal-content">
        {/* Header bar */}
        <div className="camera-modal-header">
          <h2 className="camera-modal-title">{t("cameraModalTitle")}</h2>
          <button
            type="button"
            className="camera-close-btn"
            onClick={onClose}
            aria-label={t("close")}
          >
            <X size={22} />
          </button>
        </div>

        {/* Viewfinder area */}
        <div className="camera-viewfinder-container">
          {!capturedUrl && !errorType && (
            <>
              <video
                ref={videoRef}
                className="camera-video"
                autoPlay
                playsInline
                muted
              />

              {/* Guide Overlay Reticle */}
              <div className="camera-reticle" aria-hidden="true">
                <div className="camera-reticle-corner top-left" />
                <div className="camera-reticle-corner top-right" />
                <div className="camera-reticle-corner bottom-left" />
                <div className="camera-reticle-corner bottom-right" />
              </div>

              <div className="camera-guideline-badge">
                <span>{t("cameraInstruction")}</span>
              </div>
            </>
          )}

          {/* Captured photo preview */}
          {capturedUrl && (
            <div className="camera-preview-wrapper">
              <img
                src={capturedUrl}
                alt={t("previewTitle")}
                className="camera-captured-image"
              />
            </div>
          )}

          {/* Error / Fallback display */}
          {errorType && (
            <div className="camera-error-container">
              <div className="camera-error-icon">
                <AlertTriangle size={44} />
              </div>
              <p className="camera-error-message">
                {errorType === "denied"
                  ? t("cameraErrorDenied")
                  : errorType === "notfound"
                  ? t("cameraErrorNotFound")
                  : t("cameraErrorGeneric")}
              </p>
              <div className="camera-error-actions">
                <button
                  type="button"
                  className="btn btn-primary camera-action-btn"
                  onClick={handleFallback}
                >
                  <Upload size={18} />
                  <span>{t("cameraFallbackUpload")}</span>
                </button>
                <button
                  type="button"
                  className="btn btn-secondary camera-action-btn"
                  onClick={() => startCamera(facingMode)}
                >
                  <RefreshCw size={18} />
                  <span>{t("cameraTryAgain")}</span>
                </button>
              </div>
            </div>
          )}

          {isInitializing && !errorType && !capturedUrl && (
            <div className="camera-loading-overlay">
              <div className="camera-spinner" />
            </div>
          )}
        </div>

        {/* Bottom controls */}
        <div className="camera-modal-footer">
          {!capturedUrl && !errorType && (
            <div className="camera-live-controls">
              <button
                type="button"
                className="camera-control-btn icon-only"
                onClick={handleFlipCamera}
                title={t("cameraFlip")}
                aria-label={t("cameraFlip")}
              >
                <RefreshCw size={22} />
              </button>

              <button
                type="button"
                className="camera-shutter-btn"
                onClick={handleSnap}
                title={t("cameraSnap")}
                aria-label={t("cameraSnap")}
                disabled={isInitializing}
              >
                <div className="camera-shutter-inner" />
              </button>

              <button
                type="button"
                className="camera-control-btn icon-only"
                onClick={handleFallback}
                title={t("cameraFallbackUpload")}
                aria-label={t("cameraFallbackUpload")}
              >
                <Upload size={22} />
              </button>
            </div>
          )}

          {capturedUrl && (
            <div className="camera-review-controls">
              <button
                type="button"
                className="btn btn-secondary camera-review-btn"
                onClick={handleRetake}
              >
                <RotateCcw size={18} />
                <span>{t("cameraRetake")}</span>
              </button>
              <button
                type="button"
                className="btn btn-primary camera-review-btn"
                onClick={handleUsePhoto}
              >
                <Check size={18} />
                <span>{t("cameraUsePhoto")}</span>
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default function CameraCaptureModal({ isOpen, onClose, onCapture, onFallbackFile }) {
  if (!isOpen) return null;
  return (
    <CameraViewfinder
      onClose={onClose}
      onCapture={onCapture}
      onFallbackFile={onFallbackFile}
    />
  );
}
