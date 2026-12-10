
import json
import runpy
import sys

from pathlib import Path
from datetime import datetime

import pandas as pd
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
ROOT = APP_DIR.parent
sys.path.insert(0, str(ROOT / "03_RAG_Research_Assistant"))

from neuroai_rag_component import answer_question

PAGE = st.sidebar.radio(
    "NeuroAI Modules",
    [
        "EEG Classification",
        "RAG Research Assistant",
        "Experimental Metrics"
    ]
)

if PAGE == "EEG Classification":

    # Reuse the original application without modifying
    # its trained weights, preprocessing or labels.

    original = ROOT / "02_EEG_Classification" / "app.py"

    if original.exists():

        runpy.run_path(
            str(original),
            run_name="__main__"
        )

    else:

        st.error("Original EEG application not found.")

elif PAGE == "RAG Research Assistant":

    st.title("NeuroAI")
    st.subheader("RAG Research Assistant")

    st.caption(
        "TF-IDF | Cosine Similarity | "
        "Qwen 2.5:0.5B | Local Ollama"
    )

    question = st.text_area(
        "Research question",
        value=(
            "How many EEG channels were used, "
            "and what was the sampling frequency?"
        )
    )

    if st.button("Generate Research Answer"):

        if not question.strip():

            st.warning("Enter a question.")

        else:

            try:

                with st.spinner("Processing request"):

                    result = answer_question(question)

                st.session_state["rag_result"] = result

                folder = (
                    APP_DIR / "rag_evidence"
                    / "integrated_live_runs"
                )

                folder.mkdir(
                    parents=True, exist_ok=True
                )

                stamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S_%f"
                )

                (folder / (stamp + ".json")).write_text(
                    json.dumps(result, indent=2),
                    encoding="utf-8"
                )

            except Exception as error:

                st.error(str(error))

    if "rag_result" in st.session_state:

        result = st.session_state["rag_result"]

        st.subheader("Generated Answer")
        st.write(result["response"])

        a, b, c = st.columns(3)

        a.metric(
            "Elapsed time",
            f'{result["elapsed_s"]:.3f} s'
        )

        b.metric(
            "Cosine similarity",
            f'{result["similarity"]:.4f}'
        )

        c.metric(
            "Model called",
            str(result["model_called"])
        )

        st.write(
            "Retrieved source:",
            result.get("source")
        )

        with st.expander("Documentary Evidence"):

            st.write(result.get("evidence", ""))

        with st.expander("Original Execution Record"):

            st.json(result)

        st.warning(
            "Academic prototype. Retrieved evidence "
            "does not guarantee answer correctness."
        )

else:

    st.title("NeuroAI")
    st.subheader("Experimental Metrics")

    manifest = APP_DIR / "neuroai_metrics_inventory.json"

    if manifest.exists():

        files = json.loads(
            manifest.read_text(encoding="utf-8")
        )

        for item in files:

            path = ROOT / item["path"]

            st.subheader(item["name"])

            if path.exists():

                data = pd.read_csv(path)

                st.dataframe(
                    data, use_container_width=True
                )

                st.download_button(
                    "Export CSV",
                    path.read_bytes(),
                    file_name=path.name,
                    mime="text/csv",
                    key=str(path)
                )

            else:

                st.warning("Evidence file unavailable.")

    else:

        st.warning("Metrics inventory unavailable.")

    st.caption(
        "Previously saved experimental evidence. "
        "These are not live performance measurements."
    )
