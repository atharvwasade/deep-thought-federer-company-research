# Proposal: Sourcing 1,000 ICP-Qualified Companies in One Month
### DeepThought — Business Analytics Internship

---

## 1. Executive Summary & Funnel Architecture

To build a high-priority, qualified pipeline of **1,000 "Federer" companies** in 30 days, we must deploy a multi-stage automated sourcing and qualification funnel. This strategy combines bulk database extraction, automated web scraping, API-driven LLM qualification, and programmatic quality control. 

Given an average **30% yield** at the qualification gates, we must start with an initial universe of **approx. 3,500 companies** to deliver 1,000 highly qualified, A/B-band Federer prospects.

```mermaid
graph TD
    A["Raw Universe: 3,500 Companies (MCA, GST, Zauba, Indiamart)"] -->|"Step 1: Automated Scripting"| B["Filtered Universe: 2,500 Companies (E1 & E2 Gates)"]
    B -->|"Step 2: LLM Web Scraper & API"| C["Qualified List: 1,200 Companies (C3-C8 Scores)"]
    C -->|"Step 3: Human-in-the-Loop Audit"| D["Final ICP Pipeline: 1,000 Companies (A/B Band)"]
```

---

## 2. Universe Sourcing (The Top of the Funnel)

We will pull the initial raw database of **3,500-4,000 companies** across India's industrial hubs using structured, high-yield sources:

1.  **Ministry of Corporate Affairs (MCA) & RoC Registries**: Programmatic extraction of active private/public unlisted companies registered under specific NIC (National Industrial Classification) codes:
    *   *NIC 20* (Specialty Chemicals)
    *   *NIC 21* (Pharmaceuticals and Biotech)
    *   *NIC 26* (Computer, Electronic, Optical Products - Sensors)
    *   *NIC 28* (Machinery & Equipment - Precision Engineering)
    *   *NIC 10* (Food Products)
2.  **Zauba Corp & Tofler API**: Querying by industry vertical and financial brackets (paid-up capital corresponding to Rs.30Cr–Rs.500Cr turnover).
3.  **Industrial Exhibitions & Trade Shows**: Scraping exhibitor directories from major national forums:
    *   *IMTEX* (Indian Machine Tool Exhibition)
    *   *CHEMSPEC India* (Specialty Chemicals)
    *   *BioAsia* (Biotechnology & Life Sciences)
    *   *Medical Device Expo India*
4.  **B2B Industrial Directories**: Programmatic scraping of verified "Premium" and "Star Seller" listings on IndiaMART and TradeIndia under high-value niches.

---

## 3. Automated Qualification Pipeline (The Mid-Funnel)

To qualify companies at scale without losing accuracy, we will build an automated pipeline using Python, Selenium, and the Gemini/Claude API.

```
[Raw Company List] 
       │
       ▼
[Python Scraper] ──► Extracts: About Us, Products, MCA records, LinkedIn jobs
       │
       ▼
[Gemini 1.5 Flash API] (Parallel Prompting)
       │
       ├──► Gate E1 Audit (Manufacturer vs. Trader)
       ├──► Gate E2 Audit (India-presence)
       ├──► Revenue Band Check
       └──► Owner Structure Audit
       │
       ▼
[Filtered Candidates]
```

### Script Execution Logic
1.  **Web Scraping & Metadata Extraction**: A Python script runs in parallel to:
    *   Locate the company website via Google Custom Search API.
    *   Scrape the `About Us`, `Products`, and `News` pages.
    *   Search LinkedIn for active job postings and executive titles.
    *   Pull the latest MCA public data (directors, appointment dates).
2.  **Parallel LLM Prompting (Gemini 1.5 Flash)**: The scraped text is sent to the Gemini API with structured JSON schema outputs:
    *   *E1 Prompt*: "Analyze this company description. Is it a primary manufacturer/developer (PRODUCER) or a reseller/distributor/service-provider (TRADER/SERVICE)? Provide a 1-line evidence."
    *   *C7 Prompt*: "Look for evidence of systems maturity: mentions of ERP, SAP, ISO/IATF/AS9100 certifications, or jobs requiring ERP skills. Classify as Strong/Moderate/Weak."
    *   *C8 Prompt*: "Analyze director MCA list. Are there Gen-2 family names appointed recently? Are there professional non-family CFOs/COOs? Classify as Strong/Moderate/Weak."
3.  **Automatic Scoring Calculations**: The system aggregates C1-C6 scores using the mathematical weights and flags companies scoring **>= 60 (A/B Band)**.

---

## 4. Programmatic Quality Control & Exception Handling

To eliminate false positives, missing data, and handle borderline cases, we implement a three-tiered QC check:

| Exception | Automated Detection | Automated Resolution | Human-in-the-Loop (HITL) Check |
|-----------|---------------------|----------------------|--------------------------------|
| **Falsely Labeled Producers (Traders)** | LLM scans product pages for phrases like "Authorized Distributor", "Dealer", "Importer". | Auto-flag and downgrade C1 score to Weak. | Spot audit 5% of flagged distributors to tune the prompt. |
| **Missing Websites / Placeholders** | HTTP request checks for broken links, single-page sites, or domains containing "placeholder" / "under construction". | Auto-quarantine. Flag as C2/Website Disqualified. | Manual search for alternative active URLs. |
| **PE-backed / MNC Subsidiary** | Scraping board members and checking for institutional shareholders (Advent, Sequoia, Tata, Wipro). | Flag for ownership disqualification. | Direct review by Business Analyst before pipeline push. |
| **Borderline Scores (40-59)** | System detects scores in the Borderline band. | Quarantine in "Borderline Queue". | 100% manually reviewed by a Business Analyst. |

---

## 5. Month-Long Scaling Roadmap (4-Week Sprint)

We will execute this project as a structured, 4-week agile sprint:

### Week 1: Universe Sourcing & Script Setup
*   **Goal**: Establish the raw database of 3,500 candidates and build the scraping scripts.
*   **Deliverables**:
    *   NIC-code database extraction (3,500 raw rows).
    *   Website discovery scripts and Selenium scrapers deployed.
    *   Gemini API prompt engineering and JSON parser finalized.
*   **Yield Expectation**: 3,500 raw rows with verified active website links.

### Week 2: Automated Qualification (The Big Run)
*   **Goal**: Run the automated scraping and LLM evaluation pipeline.
*   **Deliverables**:
    *   Batch script running parallel API calls (1,000 runs per day).
    *   Raw scoring matrix generated.
    *   Separation of Passes (A/B Band), Borderlines (C Band), and Fails (D Band).
*   **Yield Expectation**: ~1,500 companies pass eligibility gates and receive initial scoring.

### Week 3: Quality Control & Borderline Audits
*   **Goal**: Resolve quarantined/borderline cases and filter out false positives.
*   **Deliverables**:
    *   Automated audits for MNC subsidiaries and trading companies.
    *   Manual review of the 300 quarantined "Borderline" cases.
    *   Enrichment of missing decision-maker names and backgrounds.
*   **Yield Expectation**: 1,100 qualified, enriched prospects.

### Week 4: Final Pipeline Assembly & Personalization Enrichment
*   **Goal**: Package the final 1,000 qualified companies with personalized hooks.
*   **Deliverables**:
    *   Run specialized LLM prompt to generate the "Personalization Hook" based on recent news or unique capabilities.
    *   Perform final statistical checks on scoring distributions.
    *   Export clean, verified CSV and push to the sales pipeline.
*   **Yield Expectation**: **1,000 highly qualified A/B-Band Federer Prospects (100% complete).**

---

## 6. Funnel Yield Projections

```
[ Raw Universe: 3,500 Companies ]
              │
              ├──► Fails E1 (Trader/CRO/Services)  ──► 600 Disqualified
              ├──► Fails E2 (No Indian Plant/HQ)  ──► 200 Disqualified
              ├──► Fails Revenue Band / MNC        ──► 200 Disqualified
              ▼
[ Filtered Universe: 2,500 Companies ]
              │
              ├──► Fails scoring gates (<60 points) ───► 1,100 Disqualified
              ├──► Quarantined Borderline (40-59)   ───► 200 Manually Reviewed (50% recovered)
              ▼
[ Verified A/B Band Pipeline: 1,100 Companies ]
              │
              └──► Final Quality Control Auditing   ───► 100 Dropped (False Positives)
              ▼
[ Final Pipeline Push: 1,000 Qualified Prospects ]
```
