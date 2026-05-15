# Inflation Meter

A personal inflation calculator that shows how India's CPI inflation affects your specific household, based on how you actually spend.

## Run & Operate

- `streamlit run streamlit-app/app.py --server.port 8000` — run the app (via the "Inflation Calculator" workflow)
- To update monthly data: edit `streamlit-app/constants.py` — see the MONTHLY UPDATE GUIDE comment at the top of that file

## Stack

- Python 3.11, Streamlit, Pandas, Altair
- Single-page app: `streamlit-app/app.py` + `streamlit-app/constants.py`
- No database, no auth, no backend

## Where things live

- `streamlit-app/app.py` — all UI and calculation logic
- `streamlit-app/constants.py` — all CPI data, category mappings, quintile thresholds, and the monthly update guide

## Data sources

- **CPI inflation rates**: MoSPI CPI Press Release (monthly). Current data: April 2026 (Provisional), released 12 May 2026.
- **CPI division weights**: MoSPI CPI 2024 series launch documentation, 12 February 2026. Derived from HCES 2023-24.
- **Quintile thresholds**: HCES 2023-24 (NSO), All India combined, scaled to ~4.4-person household (NFHS-5 average).
- **Methodological note**: CPI weights are from HCES 2023-24; quintile thresholds are approximated from HCES 2023-24. Consistent vintage throughout. Differences vs. 2022-23 are within 8–10%.

## Architecture decisions

- All data is in `constants.py` so non-technical users can update CPI numbers monthly without touching app logic.
- `st.session_state` stores calculated results so the what-if sensitivity slider reruns without re-submitting the form.
- Quintile thresholds use household spend (MPCE × 4.4) rather than per-capita, since users enter total household spend.
- Helper text rendered as inline HTML `<p>` rather than `st.caption()` for finer font-size control.

## User preferences

- No custom CSS except where explicitly requested for specific sizing/spacing.
- No database, auth, multi-page nav, or PDF upload (planned v2).
- Helper text always visible (not tooltip-only).

## Gotchas

- Streamlit hot-reloads on file save in development, but restart the workflow after dependency changes.
- The `help=` tooltip param was removed from form widgets; helper text is shown via `st.markdown()` instead.
- Port 8080 is taken by the API server artifact. Streamlit runs on 8000.

## Pointers

- Deployment artifact registration lives at `artifacts/inflation-meter/.replit-artifact/artifact.toml`. The Python source files stay in `streamlit-app/`. The artifact directory has no Python files — it exists only so Replit's deployment router picks up the service.
