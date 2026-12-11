# Step-by-step notebook edition

Open Fixed_Income_Lifecycle.ipynb and run cells in order using Shift + Enter. Install dependencies with `%pip install -r requirements.txt` in a notebook cell and restart the kernel. The revised notebook separates activities and expands compact Python statements. Outputs have been cleared for fresh execution; previously generated files remain in outputs/. Part C still requires at least 300 genuine documents and permitted internet access if the local CSV is absent.

# Fixed-income pricing and interest-rate risk — DSC8203
Topic: Predictive modelling of fixed-income securities prices and interest rate risk using statistical modelling, machine learning and NLP: evidence from the US Treasury market (1990–2024).

## Run
1. Extract the ZIP into one folder. Open a terminal there. Create a Python virtual environment if desired.
2. `python -m pip install -r requirements.txt`
3. `jupyter notebook` then open `Fixed_Income_Lifecycle.ipynb` and Run All. Keep the supplied CSV beside it. The notebook creates outputs/ with raw and clean data, models, comparison and uncertainty estimates.
4. The NLP cell needs internet access to Federal Reserve speech pages or a lawful local fed_speeches.csv (date,url,text). Verify at least 300 distinct documents; inspect source terms before redistribution. No corpus is included. If acquisition fails, obtain the corpus separately and rerun the NLP cell.
5. `streamlit run app.py` from this folder after model training.

## Examination checklist
Part A: framing, acquisition, cleaning, features, EDA and hypotheses. Part B: HAC OLS, diagnostics, expanding validation, three ML models, selection, tuning, ablation, comparison, risk. Part C: optional speech acquisition, TF-IDF clustering, contextual integration and Streamlit. The final PDF report, slides, GitHub repository and student contribution evidence remain to be prepared. Replace AccessNos in output filenames with both actual access numbers. Review every output and add specific interpretation in markdown after each activity before submission. Check institutional academic integrity rules.

## Sources and limitations
US Treasury: https://home.treasury.gov/interest-rates-data-csv-archive/ ; Federal Reserve: https://www.federalreserve.gov/newsevents/speeches.htm . CSV contains par yields, not traded prices. Pricing assumes a hypothetical fixed coupon bond and flat yield. No claim of Uganda market calibration. The notebook is a reproducible implementation draft, not a verified final examination submission. Network acquisition and Streamlit need local testing. No private information is used.

## Updated execution status
Structured cells 1–15 executed successfully in the development environment; saved outputs and fitted models are included. Part C uses AccessNos_text.csv in the project root, resumes collection from the official Federal Reserve speech archives (2010–2024), checks robots.txt and saves each accepted document. Review website terms before running. Target 500, minimum 300 unique eligible documents. Internet access was blocked by DNS in the development environment, so no genuine text CSV is included and NLP has not been validated against live pages. Run Part C on an internet-connected computer; if collection fails, supply a genuine CSV with document_id, publication_date, title, author, document_type, source, source_url, word_count and text. The notebook deliberately fails if fewer than 300 eligible documents are available. Streamlit code is included but not browser-tested. Report and slides are not included.
