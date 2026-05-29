# DeepThought Target Company Research Assignment
### Business Analytics Internship — "Federer" ICP Research (Pune Hub)

---

## 📌 Project Overview
This repository contains the target company research and scale-up strategy for **DeepThought’s Business Analytics Internship**. 

DeepThought is a B2B execution consulting and SaaS platform (PDGMS) that helps Rs.50Cr–Rs.500Cr companies improve operations. This project focuses on identifying and scoring **"Federer" companies** (ambitious, growth-oriented, independent, promoter-driven manufacturers with high systems maturity) in the **Pune Industrial Hub** (Bhosari, Chakan, Hadapsar, Satara, and Wai clusters).

---

## 📂 Repository Structure

```
├── README.md                      # Executive summary & quick-start guide
├── target_companies_polished.csv  # 25 high-priority qualified passes + 5 audited fails
├── methodology.md                 # Hub logic, segment strategy, and eligibility gates
├── proposal_1000.md               # 30-day strategy to scale to 1,000 qualified companies
├── compile_research.py            # Python compilation script for research data
├── sort_csv.py                    # Script to separate passes/fails and sort logically
└── sourcing_pipeline_schematic.png # Hand-drawn blueprint diagram of the scale-up funnel
```

---

## ⚙️ Target Hub & Segment Strategy
*   **Target Hub**: Pune, Maharashtra (including surrounding corridors: Satara, Wai, and Kurkumbh MIDC).
*   **Selected Industry Segments**:
    *   **Precision Auto Components & Engineering (Basket C)**: High-tolerance CNC machining, engine component machining, gear transmissions.
    *   **Industrial Sensors & Instrumentation (Basket B)**: Metrology CMM systems, level transmitters, flow meters, dynamic checkweighers, power electronics.
    *   **Specialty Food & Agri-Inputs (Basket B & C)**: Cryogenic grinding, retort convenience packaging, biological agri-inputs.
    *   **Specialty Diagnostics & Medical Devices (Basket A & B)**: PCR/Genomics kits, sterile orthopedic titanium implants.

---

## 📊 Summary of Research Results
Out of dozens of companies audited, **30 companies** were profiled and scored:
*   **25 Passes (A/B Band, Federer Score >= 90)**: High-priority target companies with verified in-house manufacturing, active websites, promoter-driven ownership, and strong systems maturity (SAP/ERP or advanced quality certifications like AS9100/ISO13485).
*   **5 Fails (D-Band, Auto-disqualified)**: Documented with clear operational reasoning to demonstrate research discipline:
    *   *Revenue Exceeded (>Rs.500Cr)*: **Forbes Marshall** (Rs.1,440 Cr).
    *   *Corporate Acquisition (Lost Promoter Dynamic)*: **Wipro PARI** (Wipro) and **SFS Group India** (Swiss MNC).
    *   *No Active Corporate Website*: **Melzer Chemicals** and **Tamboli Engineers** (holding placeholders only).

The complete dataset is formatted exactly to the template in [target_companies_polished.csv](./target_companies_polished.csv).

---

## 🚀 The 1,000-Company Scale-Up Proposal
To scale the qualification pipeline to **1,000 ICP-qualified companies in 30 days**, we proposed a three-stage automated funnel:
1.  **Top-of-Funnel Sourcing**: Extracting 3,500 raw candidates via MCA registration databases (NIC Codes 20, 21, 26, 28) and trade exhibitor lists (IMTEX, BioAsia).
2.  **Mid-Funnel Automated Qualification**: Python Selenium scrapers combined with parallel **Gemini 1.5 Flash API** prompting to check E1/E2 gates and pre-calculate scores in structured JSON.
3.  **Human-in-the-Loop Quality Control**: Programmatic flags to quarantine borderline cases and spot-audit false positives, managed in weekly agile sprints.

The full plan and weekly sprint roadmap are detailed in [proposal_1000.md](./proposal_1000.md).

---

## 🛠️ Code & Execution
All files were generated programmatically to maintain database integrity:
*   `compile_research.py`: Run this script to re-compile the raw database structures.
*   `sort_csv.py`: Cleans the output, sorts passes by score descending, and cleanly groups disqualified fails at the bottom.

To run the pipeline:
```bash
python compile_research.py
python sort_csv.py
```
