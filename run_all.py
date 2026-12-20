"""
run_all.py  --  reruns the whole v2.3 analysis in order, from the repository root.

    python run_all.py              rebuild the site layer, run every test, check, figure and map
    python run_all.py --download   also run the downloads first (needs internet and your own GADM file)

The downloads skip files that already exist, so --download is only needed for a fresh copy of the repository.
Every step writes to data/sites_v23/ or outputs/. The numbers in outputs/v23/results_v23.json should come out
the same as the committed ones (only the run times in "runtime_s" change).
"""
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
# The scripts in scripts/analysis import each other, and the figure scripts import robustness_v23. Python finds a
# module next to the script it runs, and this also works where that default is switched off (PYTHONSAFEPATH).
ENV = dict(os.environ, PYTHONPATH=os.pathsep.join(
    [os.path.join(ROOT, "scripts", "analysis"), os.path.join(ROOT, "scripts", "figures")]
    + ([os.environ["PYTHONPATH"]] if os.environ.get("PYTHONPATH") else [])))

DOWNLOADS = [
    ("City boundaries from your GADM file", "scripts/acquisition/extract_city_boundaries.py"),
    ("Walking network and services, city boundary + 2 km", "scripts/acquisition/download_network_buffered.py"),
    ("Doctors, bakeries, Wikidata candidates, Bochum monument list", "scripts/acquisition/download_v23_inputs.py"),
    ("Wikipedia articles of the candidates", "scripts/acquisition/download_v23_articles.py"),
]
STEPS = [
    ("Site layer by the written rule", "scripts/sites/build_site_layer_v23.py"),
    ("All v2.3 tests", "scripts/analysis/robustness_v23.py"),
    ("Extra check (not in the plan)", "scripts/analysis/exploratory_v23_adjusted_near.py"),
    ("Checks after the independent review (not in the plan)", "scripts/analysis/exploratory_v23_review_checks.py"),
    ("Per-cell access table for the dashboard", "scripts/analysis/export_cell_access_v23.py"),
    ("Figures 2 to 4", "scripts/figures/plot_v23_figures.py"),
    ("Interactive maps for the dashboard", "scripts/figures/build_interactive_maps_v23.py"),
    ("Figure 1, study area", "scripts/figures/map4_study_area.py"),
]


def main():
    steps = (DOWNLOADS if "--download" in sys.argv else []) + STEPS
    for i, (name, script) in enumerate(steps, 1):
        print(f"\n[{i}/{len(steps)}] {name}  ({script})", flush=True)
        t0 = time.time()
        subprocess.run([sys.executable, script], cwd=ROOT, check=True, env=ENV)
        print(f"      done in {time.time() - t0:.0f} s", flush=True)
    print("\nAll steps finished. Start the dashboard with:  cd dashboard && streamlit run app.py")


if __name__ == "__main__":
    main()
