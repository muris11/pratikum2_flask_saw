from flask import Flask, render_template
import pandas as pd
from pathlib import Path

app = Flask(__name__)

DATA_DIR = Path("data")
KRI_PATH = DATA_DIR / "kriteria.csv"
ALT_PATH = DATA_DIR / "alternatif.csv"


def load_csv(path: Path) -> pd.DataFrame:
    """Membaca file CSV. Jika file tidak ada, kembalikan DataFrame kosong."""
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()


def build_matrix_and_normalization(kriteria: pd.DataFrame, alternatif: pd.DataFrame):
    kode_kriteria = kriteria["kode"].tolist()

    # Pastikan kolom numerik tersedia dan valid
    matrix = alternatif[kode_kriteria].apply(pd.to_numeric, errors="coerce")
    if matrix.isnull().any().any():
        raise ValueError("Semua nilai alternatif untuk kolom kriteria harus berupa angka.")

    max_values = matrix.max()
    min_values = matrix.min()

    norm_matrix = matrix.copy()

    for col in matrix.columns:
        tipe = kriteria.loc[kriteria["kode"] == col, "tipe"].values[0].strip().lower()
        if tipe == "benefit":
            pembagi = max_values[col]
            norm_matrix[col] = 0 if pembagi == 0 else matrix[col] / pembagi
        elif tipe == "cost":
            pembilang = min_values[col]
            norm_matrix[col] = 0 if (matrix[col] == 0).any() else pembilang / matrix[col]
        else:
            raise ValueError(f"Tipe kriteria untuk {col} harus 'benefit' atau 'cost'.")

    return matrix, norm_matrix


@app.route("/")
def index():
    kriteria = load_csv(KRI_PATH)
    alternatif = load_csv(ALT_PATH)

    if kriteria.empty or alternatif.empty:
        return render_template(
            "index.html",
            error="File data belum lengkap. Pastikan kriteria.csv dan alternatif.csv tersedia di folder data.",
            matrix=None,
            norm_matrix=None,
            kriteria_info=[],
            alternatif_info=[],
        )

    required_kriteria = {"kode", "tipe"}
    if not required_kriteria.issubset(kriteria.columns):
        return render_template(
            "index.html",
            error="kriteria.csv minimal harus memiliki kolom: kode dan tipe.",
            matrix=None,
            norm_matrix=None,
            kriteria_info=[],
            alternatif_info=[],
        )

    kode_kriteria = kriteria["kode"].tolist()
    missing_cols = [col for col in kode_kriteria if col not in alternatif.columns]
    if missing_cols:
        return render_template(
            "index.html",
            error=f"alternatif.csv belum memiliki kolom kriteria berikut: {', '.join(missing_cols)}",
            matrix=None,
            norm_matrix=None,
            kriteria_info=[],
            alternatif_info=[],
        )

    try:
        matrix, norm_matrix = build_matrix_and_normalization(kriteria, alternatif)
    except ValueError as exc:
        return render_template(
            "index.html",
            error=str(exc),
            matrix=None,
            norm_matrix=None,
            kriteria_info=[],
            alternatif_info=[],
        )

    matrix_html = matrix.to_html(index=False, classes="data-table", border=0)
    norm_html = norm_matrix.round(6).to_html(index=False, classes="data-table", border=0)

    return render_template(
        "index.html",
        error=None,
        matrix=matrix_html,
        norm_matrix=norm_html,
        kriteria_info=kriteria.to_dict(orient="records"),
        alternatif_info=alternatif.to_dict(orient="records"),
    )


if __name__ == "__main__":
    app.run(debug=True)
