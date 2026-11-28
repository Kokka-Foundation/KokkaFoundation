# Framework for Shared Resources, At-Cost Contracting, and Pro-Bono Services

**Parties:** **Kokka & Company** (for-profit technology consulting firm) and **Kokka Foundation** (Pennsylvania nonprofit corporation, organized under IRC §501(c)(3), Pittsburgh, PA)

**Status:** DRAFT. This is for review by Pennsylvania nonprofit counsel and a CPA before adoption by the Foundation's board.

This document sets the structural, legal, and operational boundaries for the relationship between Kokka & Company and Kokka Foundation. Its purpose is to let Kokka & Company contribute its technical skills to Pittsburgh communities while preventing private inurement, excess benefit transactions, and procurement conflicts.

---

## 1. Charitable Purpose & Tax Classification

*   **Mission:** The Foundation has two program areas:
    *   **Civic technology:** civic technology, digital services, and technical capacity-building that benefit under-resourced communities in the Pittsburgh region and the public agencies that serve them.
    *   **MAPS (Modernization and Accountability for Public Services):** lessening the burdens of government by helping public agencies deliver public services more efficiently, effectively, and transparently (Section 5).

    All Foundation activity, including government contracts, must advance these purposes rather than general commercial software delivery or consulting.
*   **Public Charity Status:** The Foundation will seek classification as a **public charity** (expected under IRC §509(a)(2)), not a private foundation. To protect that status, the Foundation will build a diversified base of support: government program revenue, grants, and individual and institutional donations, in addition to Kokka & Company's in-kind support.
    *   *Why this matters:* If the Foundation were classified as a private foundation, the self-dealing rules of IRC §4941 would generally prohibit paying Kokka & Company **even at cost**. That would invalidate Section 4 of this framework.
*   **Exemption Application:** The Foundation will file the full **IRS Form 1023**, not the 1023-EZ, and will fully disclose this framework and the Kokka & Company relationship in it.

---

## 2. Corporate Governance & Board Compliance

To maintain an arm's-length relationship and satisfy the IRS **rebuttable presumption of reasonableness** (Treas. Reg. §53.4958-6), the following rules apply:

*   **Independent Board of Directors:** The Foundation's Board of Directors has at least three members, and a majority are independent directors. Acting together, the independent directors form the **Independent Board of Directors**. An independent member has no financial ties to, employment with, or family relationship with Kokka & Company or its owners.
*   **Disqualified Person Acknowledgment:** The Foundation treats Kokka & Company, and any Kokka & Company owner or officer serving the Foundation, as a **disqualified person** under IRC §4958.
*   **Recusal Rule:** For any contract, pro-bono agreement, statement of work, or resource-sharing arrangement involving Kokka & Company, every interested director or officer must:
    1.  formally disclose the conflict;
    2.  leave the meeting during deliberation; and
    3.  not vote.
*   **Comparability Data:** Before approving any paid Kokka & Company engagement, the Independent Board of Directors must review at least **two to three written market comparables**. Examples are published rates or quotes for comparable intern or junior developer labor from unrelated firms.
*   **Contemporaneous Board Minutes:** Each approval must be recorded in the minutes before the later of (a) the next board meeting or (b) 60 days after the decision. The minutes must include:
    *   the terms approved;
    *   the directors present and voting, and those who recused;
    *   the comparability data relied upon; and
    *   the following statement:
    > *"The Independent Board of Directors reviewed the terms and the comparability data presented, and determined that the services and resources provided by Kokka & Company are at or below fair market value, strictly serve the charitable mission of Kokka Foundation, and provide no excess private benefit to Kokka & Company or any disqualified person."*
*   **Conflict of Interest Policy:** The Foundation adopts a written conflict-of-interest policy based on the IRS sample policy, incorporating this section. Directors and officers sign an annual disclosure statement.

---

## 3. Infrastructure & IT Separation

The Foundation operates its **own** digital infrastructure, separate from Kokka & Company's.

```
[ Kokka & Company Tenant ]                 [ Kokka Foundation Tenant ]
  kokkaco.com                        kokkafoundation.org
  For-profit operations              Owned & administered by the Foundation
                                     Nonprofit-program licensing
                                     (e.g., Google Workspace for Nonprofits)
```

*   **Own Accounts:** After receiving its IRS determination letter, the Foundation will apply for nonprofit technology programs (e.g., Google Workspace for Nonprofits) in its own name.
*   **Interim Period:** Before the determination letter, Kokka & Company may pay for hosting or software seats used by the Foundation. Each such cost is logged as an **In-Kind Contribution** and is never billed back. Foundation accounts and data are moved to Foundation-owned accounts within 90 days of eligibility.
*   **Data Ownership:** All data collected through Foundation programs belongs exclusively to the Foundation, including user records and community and neighborhood metrics. Kokka & Company personnel may access it only as needed to perform an approved statement of work. Kokka & Company may never use it for commercial marketing, sales, model training, or any non-Foundation purpose.
*   **Branding:** Foundation personnel use `@kokkafoundation.org` addresses for all Foundation business.

---

## 4. At-Cost Contracting: Modernization Engineer Interns

### 4.1 Contract Flow for Government Work

```
┌───────────────────┐    Contract / Grant            ┌────────────────────────┐
│    Government     ├───────────────────────────────►│    Kokka Foundation    │
│      Agency       │◄───────────────────────────────┤  (Prime / Recipient)   │
└───────────────────┘       Delivers Software        └───────────┬────────────┘
                                                                 │
                                                                 │ Subcontract invoice
                                                                 │ (strictly AT COST)
                                                                 ▼
                                                     ┌────────────────────────┐
                                                     │    Kokka & Company     │
                                                     │  (Modernization        │
                                                     │   Engineer Interns +   │
                                                     │   senior supervision)  │
                                                     └────────────────────────┘
```

1.  **Prime Contract:** The prime contract or grant is exclusively between the **Government Agency** and **Kokka Foundation**, and the agency pays the Foundation directly.
2.  **Substantive Foundation Role:** The Foundation does more than pass work through to Kokka & Company. It retains responsibility for project management, community engagement, requirements, data ownership, and delivery.
3.  **Subcontract Agreement:** The Foundation engages Kokka & Company under a written master services agreement and a statement of work for each project, each approved under Section 2.

### 4.2 The At-Cost Rule

Kokka & Company invoices the Foundation **strictly at cost** for Modernization Engineer Interns:

> **Total Invoice = (Modernization Engineer Intern hourly wage × hours worked) + employer payroll taxes + direct infrastructure costs**

*   **No Margin:** Kokka & Company may not add a profit margin, markup, overhead allocation, or agency premium.
*   **Senior Supervision:** Supervisory and review time from senior Kokka & Company staff is handled one of two ways, specified in each statement of work:
    *   (a) billed at that staff member's hourly wage plus employer payroll taxes, on the same no-margin basis; or
    *   (b) donated and recorded as an in-kind contribution.
*   **Records & Audit:** Kokka & Company keeps timesheets, payroll records, and infrastructure receipts supporting every invoice. The Foundation, and any government agency with audit rights, may inspect them.
*   **Interns Are Paid Employees:** Modernization Engineer Interns are paid employees of Kokka & Company, compensated in compliance with the FLSA and Pennsylvania wage law. No unpaid intern labor is used on Foundation work.
*   **Personnel Qualifications:** Before bidding, the Foundation confirms that the proposed intern and supervisor staffing satisfies any labor-category, qualification, or key-personnel requirements of the prime contract.

### 4.3 Procurement & Government Transparency

*   **Disclosure:** The Foundation fully discloses Kokka & Company as its technical subcontractor and related party to the funding agency.
*   **Procurement Standards:** When federal funds are involved, the Foundation follows 2 CFR Part 200 procurement standards (§§200.318–200.320). This means either:
    *   obtaining competitive quotes in which Kokka & Company is one of the bidders; or
    *   documenting a permissible justification for noncompetitive (sole-source) procurement.

    State and local funds follow the applicable agency procurement rules.
*   **Counsel Review:** Before the first government bid, counsel confirms how the funding agency treats related-party subcontract costs.

### 4.4 Pro-Bono (Donated) Work

When Kokka & Company donates the work of Modernization Engineer Interns or other services at no charge:
*   the work is documented in a statement of work;
*   donated hours are tracked and reported to the Foundation for its in-kind records; and
*   Kokka & Company acknowledges that the value of donated labor is **not** a deductible charitable contribution (only out-of-pocket costs may be).

---

## 5. MAPS: Modernization and Accountability for Public Services

### 5.1 What the Program Covers

MAPS helps a public agency get more public value from the money and staff it already has. It has two parts:
*   **Modernization:**
    *   replacing or retiring outdated systems, with the work performed under Section 4; and
    *   redesigning processes to simplify how residents apply for, wait for, and receive services.
*   **Accountability:**
    *   operational and spending reviews that map where money and staff time go, and find duplication, unused contracts and licenses, and avoidable manual work;
    *   defining and tracking a small set of service and cost measures; and
    *   publishing spending and performance data that the agency approves for release, along with summaries of findings.

Each engagement also trains agency staff to continue the work themselves.

Every engagement follows Section 2.4 of the Bylaws: the Foundation advises, and the agency decides.

### 5.2 Charitable Character

*   **Cost-Recovery Pricing:** Fees charged to agencies recover the Foundation's costs and do not aim at a commercial return.
*   **Priority to Limited-Capacity Agencies:** The Foundation gives priority to agencies, authorities, and school districts that lack the internal capacity or budget to do this work themselves.
*   **Public Results:** The Foundation seeks each agency's agreement to publish a summary of the findings, so other public bodies can reuse the method.

### 5.3 Kokka & Company's Role & Conflicts of Interest

*   **Kokka & Company Performs the Work At Cost:** Kokka & Company performs MAPS work, including reviews and any follow-on implementation, as the Foundation's subcontractor under Section 4. It is paid strictly at cost or donates the work, and each statement of work is approved under Section 2.
*   **Foundation Follow-On Work:** If the Foundation could be engaged to carry out its own recommendation, it says so to the agency in writing when making the recommendation.
*   **Non-Public Agency Information:** Kokka & Company personnel on an engagement may not use or share non-public agency information, including budgets, vendor pricing, contract terms, and procurement plans, for any Kokka & Company commercial purpose. Each such person signs a written acknowledgment before starting work.

### 5.4 Agency Data & Access

*   **Agency Data Stays the Agency's:** Unlike Foundation program data (Section 3), data provided by an agency remains the agency's property. It is accessed only under a written data-use agreement with the agency, used only for the engagement, and returned or destroyed when the engagement ends.
*   **Agency Requirements:** Personnel follow the agency's own security, background-check, and confidentiality requirements for access to its systems.

### 5.5 Nonpartisan Work & Lobbying Limits

*   **Evidence First:** Findings are based on documented evidence and a stated method, and are presented without regard to party, candidate, or elected official.
*   **Recommendations to Legislators:** Recommendations to a city council, county council, the General Assembly, or any other legislative body, including on appropriations, are made only as nonpartisan analysis, study, or research. Anything beyond that counts against the Foundation's lobbying limits.
*   **Time Tracking:** Staff and Kokka & Company personnel record any time spent communicating with legislators or their staff about legislation, so the Foundation can report lobbying activity on its Form 990.
*   **No Campaign Use:** The Foundation does not prepare, time, or release findings to help or hurt any candidate.

---

## 6. Intellectual Property & Marketing Boundaries

*   **IP Ownership:** Software developed under this framework, whether at cost or pro bono, is either:
    *   **assigned 100% to Kokka Foundation**; or
    *   published under an approved **open-source license** (e.g., MIT, Apache 2.0).

    Kokka & Company may not hold the software under a proprietary license or later charge the Foundation or its partners to use it.
*   **Pre-Existing Kokka & Company Tools:** If a deliverable incorporates Kokka & Company's pre-existing proprietary code, the statement of work must identify that code and grant the Foundation a perpetual, royalty-free, irrevocable license to it.
*   **Incidental Marketing (Permitted):** Kokka & Company may publish factual case studies and portfolio highlights describing its philanthropic support of the Foundation. Each must be approved in writing by the Foundation and must contain no beneficiary personal data.
*   **Exploitative Marketing (Prohibited):** The Foundation may not act as a lead generator or sales agent for Kokka & Company. Foundation staff and directors may not pitch, recommend, or require that government partners or beneficiaries hire Kokka & Company for paid commercial work.

---

## 7. Annual Review

Each year, the Independent Board of Directors reviews:
*   all Kokka & Company transactions and in-kind contributions;
*   the Foundation's public-support percentage;
*   each MAPS engagement and any follow-on work by the Foundation or Kokka & Company; and
*   compliance with this framework.

They record the review in the minutes. Related-party transactions are reported on the Foundation's Form 990 (Schedule L) as required.
