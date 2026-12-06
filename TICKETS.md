# Research-Boundary Tickets: The 1D-to-3D Compiler Gap

**Paper 1 of 3 — Beyond Gene-Centric Determinism Series**  
*Collection:* [Biology Collection](https://github.com/Bel-Rick-Research/Biology) | *Hub:* [Research Program Roadmap](https://github.com/Bel-Rick-Research/Research-Roadmap)  
*Epistemic Ledger:* Open Boundaries, Derived Constants, and Empirical Demarcation Criteria

---

## Ticket Overview Table

| Ticket ID | Title | Core Problem / Boundary | Epistemic Status | Solver Module |
| :--- | :--- | :--- | :--- | :--- |
| **TICKET-01** | Scale Discontinuity & GWAS Missing Heritability | 6–9 orders of magnitude scale gap ($10^{-9}\text{ m} \rightarrow 10^{0}\text{ m}$); $60\text{–}85\%$ variance missing in additive GWAS | `[OBSERVED EMPIRICAL FACT]` | `compiler_gap_solver.py:eval_scale_discontinuity()` |
| **TICKET-02** | Knockout Asymmetry & Master Control Fallacy | Inferring 3D constructive blueprints from destructive gene deletions | `[DEDUCTIVE NECESSITY]` | `compiler_gap_solver.py:eval_knockout_asymmetry()` |
| **TICKET-03** | Regeneration Scaling & Single-Cell Morphogenesis | Allometric limb blastema stopping criteria; *Stentor* cortical patterning without cell-cell diffusion | `[OBSERVED EMPIRICAL FACT]` | `compiler_gap_solver.py:eval_regeneration_allometry()` |
| **TICKET-04** | Four Architectural Requirements of Spatial Compiler | Non-local integration, target-state storage, bidirectional hardware coupling, sequence-independent tuning | `[DEDUCTIVE NECESSITY]` | `compiler_gap_solver.py:eval_compiler_spec()` |
| **TICKET-05** | Falsifiable Demarcation Criteria (PRED-01 to PRED-04) | Operational tests: re-sculpting, proteomic equivalence, isotropic failure, boundary knockout rescue | `[OPEN BOUNDARY / HYPOTHESIS]` | `predictables_evaluator.py:eval_all_predictions()` |

---

## Detailed Ticket Specifications

### TICKET-01: Scale Discontinuity and the GWAS Missing Heritability Paradox
- **Domain:** Structural Biophysics & Quantitative Genomics
- **Problem Statement:** 
  DNA encodes linear polypeptide sequences at the nanometer scale ($\ell_{\text{protein}} \sim 10^{-9}\text{ m}$). Complex anatomy coordinates macroscopic cell populations across millimeters to meters ($L_{\text{macro}} \sim 10^{-3}\text{ to }10^{0}\text{ m}$). No explicit coordinate system exists in nucleotide strings to span this $6\text{–}9$ order-of-magnitude scale gap.
- **Quantitative Benchmark:**
  In human adult height and complex physiological traits, twin studies establish narrow-sense heritability $h^2_{\text{twin}} \approx 0.80\text{–}0.90$. Statistically significant GWAS SNPs account for $h^2_{\text{SNP}} \approx 0.05\text{–}0.20$.
- **Boundary Metric:**
  $$\Delta_{\text{scale}} = \log_{10}(L_{\text{macro}} / \ell_{\text{protein}}) \ge 6.0$$
  $$\text{Deficit Ratio } = \frac{h^2_{\text{twin}} - h^2_{\text{SNP}}}{h^2_{\text{twin}}} \ge 0.75$$
- **Resolution:** Formally establish the distinction between molecular component synthesis (Hardware Library) and coordinate-based spatial layout (Spatial Compiler).

---

### TICKET-02: The Knockout Fallacy: Necessity vs. Constructive Sufficiency
- **Domain:** Logic of Perturbative Genetics & Developmental Biology
- **Problem Statement:** 
  Standard molecular biology infers that a gene contains the "blueprint" for an organ because deleting it arrests organogenesis (e.g., *Pax6* $\rightarrow$ aniridia/eyeless). This conflates causal necessity with constructive architectural sufficiency.
- **Formal Asymmetry:**
  Let $S$ be the spatial coordinate blueprint, $P$ be an essential structural/enzymatic protein, and $O$ be the developed organ.
  $$\neg P \implies \neg O \quad \not\implies \quad P = S$$
  Destructive perturbation proves $P \in \text{Execution Cascade}$; it proves nothing about whether the nucleotide sequence of $P$ contains the 3D metric tensor $\mathbf{g}_{\mu\nu}(x, y, z)$.
- **Constructive Verification Standard:**
  A true constructive blueprint model must satisfy:
  $$\text{Genome}(1\text{D}) \xrightarrow{\text{Algorithmic Compiler}} \text{Target Geometry}(3\text{D})$$
  No such predictive mapping exists in modern molecular genetics.

---

### TICKET-03: Regeneration Allometry and Intracellular Morphogenesis
- **Domain:** Morphodynamics, Regeneration & Ciliate Cortical Patterning
- **Problem Statement:**
  Local chemical diffusion models (Turing patterns) are scale-dependent and stochastic. They cannot account for:
  1. **Allometric limb restoration:** Axolotl blastema growth rate $dL/dt$ scales dynamically until matching the contralateral unamputated limb:
     $$\lim_{t \to t_{\text{end}}} |L_{\text{regenerating}}(t) - L_{\text{contralateral}}| = 0$$
  2. **Intracellular patterning in *Stentor coeruleus*:** Single cells ($1\text{–}2\text{ mm}$) possess anterior-posterior and circumferential polarity, oral bands, and striping that regenerate without intercellular diffusion gradients or cellular division.
  3. **Inherited cortical grafts:** Microsurgical inversion of cortical rows is stably inherited across generations without genomic alterations (Tartar 1961, Sonneborn 1964).
- **Resolution:** Spatial coordinate memory exists as a continuous physical grid (bioelectric/cortical field) that acts independently of nuclear genomic sequence.

---

### TICKET-04: Architectural Specifications for the Non-Genomic Spatial Compiler
- **Domain:** Systems Engineering & Theoretical Biophysics
- **Problem Statement:**
  What physical specifications must be satisfied by the missing spatial coordinate layer?
- **Four Required Pillars:**
  1. **Non-Local Spatial Integration:** Propagation speed and coherence length must span $10^{-3}\text{ to }10^{0}\text{ m}$ faster than diffusion ($v \gg D / L$).
  2. **Target-State Storage:** Low-dimensional topological attractor storing anatomical set-points ($L_{\text{target}}, \theta_{\text{target}}$).
  3. **Bidirectional Hardware Coupling:** Reads membrane potential / cytoskeletal tension to direct gene expression; modulated by ion channels and metabolic pumps.
  4. **Sequence-Independent Reconfigurability:** Same genome must produce alternative stable macro-geometries under different field boundary conditions (e.g., planarian 2-headed phenotype, locust polyphenism).
- **Handoff:** Paper 2 formalizes the physical substrate as non-equilibrium endogenous bioelectric voltage gradients coupled to non-coding DNA helical antenna arrays.

---

### TICKET-05: Falsifiable Demarcation Criteria (PRED-01 to PRED-04)
- **Domain:** Experimental Protocol & Demarcation
- **Problem Statement:**
  Demarcate the 1D-to-3D Compiler Gap framework from standard genetic determinism through four sharp experimental tests.
- **Predictions Ledger:**
  - **PRED-01 (Sequence-Invariant Anatomical Re-Sculpting):** Stable trans-regenerative altered anatomy without DNA sequence mutations. Falsified if altered form reverts to native geometry upon re-amputation or requires permanent DNA mutation.
  - **PRED-02 (Proteomic Equivalence Under Geometric Divergence):** Divergent macro-morphologies exhibit overlapping baseline structural proteomes during initial symmetry-breaking. Falsified if each morphology requires unique "shape-building" structural proteins.
  - **PRED-03 (Naked-Genome Bootstrapping Failure):** Intact genome in isotropic, unpatterned synthetic vesicle fails to break symmetry into bilateral embryo. Falsified if unpolarized vesicle spontaneously develops bilateral body plan.
  - **PRED-04 (Compiler Override in Knockouts):** Exogenous field boundary conditions rescue macro-geometry in regulatory gene knockouts. Falsified if boundary restoration never rescues gross organ morphology.
