import os
import io
import base64
import csv
from datetime import datetime

import pandas as pd
import easyocr
from PIL import Image
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
ETIKET_CSV = os.path.join(DATA_DIR, "etiketler.csv")
ESLESEN_CSV = os.path.join(DATA_DIR, "eslesen_etiketler.csv")

# EasyOCR reader (lazy init)
_reader = None


def get_reader():
    global _reader
    if _reader is None:
        _reader = easyocr.Reader(["tr", "en"], gpu=False)
    return _reader


def load_etiketler():
    """CSV'den etiket listesini yukle."""
    df = pd.read_csv(ETIKET_CSV)
    return df


def save_eslesen(etiket_kodu, urun_adi, kategori, okunan_text):
    """Eslesen etiketi ayri CSV'ye kaydet."""
    file_exists = os.path.exists(ESLESEN_CSV)
    with open(ESLESEN_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["etiket_kodu", "urun_adi", "kategori", "okunan_text", "tarih"])
        writer.writerow([etiket_kodu, urun_adi, kategori, okunan_text, datetime.now().isoformat()])


def match_etiket(ocr_text, etiketler_df):
    """OCR'dan okunan texti etiket listesiyle karsilastir."""
    ocr_upper = ocr_text.upper().replace(" ", "").replace("-", "").replace(".", "")
    results = []
    for _, row in etiketler_df.iterrows():
        kod = str(row["etiket_kodu"]).upper().replace(" ", "")
        if kod in ocr_upper:
            results.append({
                "etiket_kodu": row["etiket_kodu"],
                "urun_adi": row["urun_adi"],
                "kategori": row["kategori"],
                "eslesti": True
            })
    return results


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/etiketler")
def etiketler():
    """Tum etiket listesini dondur."""
    df = load_etiketler()
    return jsonify(df.to_dict(orient="records"))


@app.route("/eslesen")
def eslesen():
    """Eslesmis etiketleri dondur."""
    if not os.path.exists(ESLESEN_CSV):
        return jsonify([])
    df = pd.read_csv(ESLESEN_CSV)
    return jsonify(df.to_dict(orient="records"))


@app.route("/tara", methods=["POST"])
def tara():
    """Gonderilen resmi OCR ile oku ve etiketlerle karsilastir."""
    data = request.get_json()
    if not data or "image" not in data:
        return jsonify({"error": "Resim gonderilmedi"}), 400

    # Base64 decode
    image_data = data["image"]
    if "," in image_data:
        image_data = image_data.split(",")[1]

    image_bytes = base64.b64decode(image_data)
    image = Image.open(io.BytesIO(image_bytes))

    # OCR
    reader = get_reader()
    results = reader.readtext(
        io.BytesIO(image_bytes) if image.mode == "RGB" else io.BytesIO(image_bytes),
        detail=0
    )
    ocr_text = " ".join(results)

    # Etiket karsilastirma
    etiketler_df = load_etiketler()
    eslesme = match_etiket(ocr_text, etiketler_df)

    # Eslesen etiketleri kaydet
    for item in eslesme:
        save_eslesen(item["etiket_kodu"], item["urun_adi"], item["kategori"], ocr_text)

    return jsonify({
        "okunan_text": ocr_text,
        "eslesme": eslesme,
        "eslesen_sayisi": len(eslesme)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
