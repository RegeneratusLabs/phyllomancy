# Mineral Nutrition, Pests and Diseases — Agronomic Evidence Base

**Purpose.** This is the agronomic reference layer for an offline leaf-diagnosis system that must (a) separate nutrient disorders from pests and pathogens, (b) connect visible symptoms to *both* an organism and a soil/biological cause, and (c) recommend organic/regenerative corrections only.

**Who this is for.** A careful practitioner or the engineer building the diagnostic engine. It is deliberately conservative: it says "cannot be told from a photo" where that is the truth, and it grades evidence rather than asserting.

**Scope and exclusions.** No synthetic pesticide advice. No home-remedy recipes presented as cures. Regulatory statements are US-centric (USDA National Organic Program) with explicit warnings that other jurisdictions differ.

---

## 0. How to read this document

### 0.1 Separation of statement types

Every entry is written so that three things stay distinct:

| Tag | Meaning | Diagnostic engine use |
|---|---|---|
| **O** (observation) | What is visible/measurable in the image, sample or test | May be asserted from input |
| **I** (inference) | The best mechanistic explanation consistent with O | Must be phrased as a hypothesis with alternatives |
| **R** (recommendation) | An action with a stated confidence and a "do not" clause | Must carry a confidence score and contraindications |

Anything in this document marked `unverified` is recalled general knowledge or a rule-of-thumb number that I could **not** confirm against a fetched source in this pass. Treat those as leads to check locally, never as citable fact.

### 0.2 Evidence grades for efficacy and mechanism claims

| Grade | Definition | How the engine should speak |
|---|---|---|
| **S** — strong | Multiple independent field trials or meta-analyses, consistent direction, plausible mechanism, extension consensus | "is supported" |
| **M** — moderate | Consistent extension/university consensus plus some trial data; effect size varies by soil, crop, season | "is generally supported, but variable" |
| **L** — limited | Few or small trials, one crop, glasshouse-only, or mechanism inferred from model species | "is plausible; field evidence is thin" |
| **A** — anecdotal | Practitioner reports, no controlled comparison, or contradicted by available data | "is not established" / "do not rely on" |

**Important asymmetry:** a *mechanism* can be grade S (we know silicon deposits in epidermis and reduce penetration) while a *field treatment recommendation* is grade L (we do not know that your product at your rate will change your epidemic). The document grades them separately where it matters.

### 0.3 Source verification note

Every URL below was fetched or its record retrieved during preparation (HTTP 200 and topic-relevant content, or Europe PMC/DOI metadata where a publisher blocked direct fetch). Peer-reviewed entries were checked at abstract/metadata level, not full text — so quantitative claims from those papers are deliberately kept qualitative. Two sources that appeared in search results could not be retrieved and are **not** cited: a Montana State University nutrient-disorder PDF (host unresolved) and a UF/IFAS citrus greasy-spot bulletin (403). Their absence is why a few claims carry `unverified`.

### 0.4 The one rule that overrides everything

**A photograph shows a pattern; it does not show a cause.** Every visual diagnosis in this document is a hypothesis generator. Confirmation requires at least one of: a soil test, a tissue test, a hand lens, a moisture/pH/EC measurement, or a pathogen isolation. Section 6 turns this into engine rules.

---

## 1. Nutrient disorder diagnostic keys

### 1.1 The two-axis logic that actually works

Experienced diagnosticians do not memorise 14 symptom lists; they use two axes and then narrow.

**Axis 1 — mobility.** Phloem-mobile elements (N, P, K, Mg, Cl, and Mo to a degree) are re-translocated from old tissue to new. Their deficiency therefore appears **first and worst on older/lower leaves**. Immobile or poorly mobile elements (Ca, B, Fe, Mn, Zn, Cu, S) cannot be salvaged from old tissue, so deficiency appears **first on young/upper leaves, growing points, or fruit**.

**Axis 2 — pattern geometry.** Uniform pale = N or S. Interveinal (veins stay green) = Mg (old), Fe/Mn (young). Marginal = K, salinity, or B. Spotting/necrotic flecks = Mn, B, or a pathogen. Distortion without much colour change = Ca, B, Cu, or herbicide.

The University of Arizona quick-reference flowchart formalises exactly this: it splits first on **age of leaf showing symptoms**, then on symptom geometry, and assigns Mg/Mo/N/P/K to older leaves and B/Ca/Cu/Zn/Fe/Mn to new growth ([AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf)).

**A caution that matters more than the key:** deficiencies produce *symmetrical* patterns — both sides of the midrib, many leaves at the same node, whole blocks of the field. Pathogens, pests and spray injury are typically **asymmetrical or patchy**. AZ1609 makes this point explicitly, and it is the single most useful discriminator available from a photograph. Penn State's diagnostic key uses the same logic in reverse: it lists nutrient deficiency as only one candidate among many for each symptom, alongside virus, herbicide, cold, root rot and mite feeding ([Penn State Extension](https://extension.psu.edu/diagnosing-poor-plant-health)).

### 1.2 Master key (mobile → immobile)

| Element | Mobility | Symptoms start | Colour pattern | Lesion / necrosis | Distortion | Typical crops where seen | Main lookalikes | Confirming test | Key source |
|---|---|---|---|---|---|---|---|---|---|
| **N** | Mobile | Oldest leaves | Uniform pale green → yellow; whole plant light green | Older leaves dry brown and drop early; no discrete spots | Stunted, thin stems; no distortion of shape | Maize, wheat, brassica leaf crops, lettuce | S deficiency; waterlogging; root rot; natural senescence | Soil nitrate + tissue N; check drainage first | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **P** | Mobile | Oldest leaves | Dark green, then purple/reddish | Necrotic margins in severe cases | Stunted, upright, delayed maturity | Tomato, maize, wheat, brassica seedlings | Cold soils (P-induced purple is often cold-driven); Mg deficiency; virus reddening | Soil P (Olsen/Bray) + tissue P; soil temperature | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **K** | Mobile | Oldest leaves | Marginal chlorosis then marginal scorch | Necrotic leaf **edges**, spots within the scorched margin | Leaf curling, weak stems | Maize, soybean, tomato, potato, banana, alfalfa | Salinity/EC burn; drought scorch; leafhopper hopperburn; herbicide | Soil exchangeable K + tissue K; EC of soil/water | [Iowa State](https://crops.extension.iastate.edu/encyclopedia/potassium-deficiency-symptoms-corn-and-soybean-what-can-we-do-about-them) |
| **Mg** | Mobile | Oldest leaves | **Interveinal** chlorosis, veins green | Necrosis in advanced stage | None typical | Tomato, citrus, apple, grape, potato, conifers | Fe/Mn deficiency (but those are on young leaves); virus mosaic; spider-mite stippling | Soil Mg + tissue Mg; check Ca:K:Mg balance and pH | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **Ca** | Immobile | Young leaves, growing points, fruit | Pale marginal band on young leaves | **Necrotic curled tips/edges** of young leaves; fruit end-rot; internal browning | Distorted, hooked, curled young leaves | Tomato (blossom-end rot), lettuce (tipburn), apple (bitter pit), celery, peanut | B deficiency; salinity burn; Phytophthora on fruit; sunscald | Tissue Ca at the *affected organ*; soil Ca + pH; moisture history | [Ohio State](https://www11.maine.gov/dacf/php/gotpests/diseases/factsheets/blos-end-rot-ohio.pdf) |
| **S** | Poorly mobile | Young leaves | Uniform pale green/yellow (not interveinal) | Rarely necrotic | Slight stunting, thin stems | Cereals, canola, brassica, legumes on sandy/low-S soils | N deficiency (but N is on old leaves); Fe (interveinal) | Soil sulfate-S (0–10 cm) + tissue S; S:N ratio | [BC Min. Ag](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/600-series/631004-1_sulphur_deficiencies_in_central_bc.pdf) |
| **Fe** | Immobile | Young leaves | **Interveinal** chlorosis; fine veins green; can bleach almost white | Necrosis only when severe | None | Citrus, grape, blueberry, apple, avocado, soybean on calcareous soil | Mn (also young, interveinal, but necrotic flecks); Mg (old leaves); herbicide | Soil pH + extractable Fe; tissue Fe (poorly correlated); visual response to test spray | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **Mn** | Immobile | Young/middle leaves | Interveinal chlorosis **plus necrotic flecks** | Small brown necrotic spots within chlorotic areas | None | Cereals, soybean, citrus, apple, sugar beet | Fe deficiency; ozone injury; pesticide flecking; thrips | Soil pH + extractable Mn; tissue Mn | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **Zn** | Immobile | Young leaves | Interveinal chlorosis, pale bands | Necrosis late | **Short internodes, rosetting, small ("little leaf")** | Citrus, maize, pecan, peach, tomato | Herbicide (2,4-D type) distortion; virus; B deficiency | Tissue Zn + soil Zn; pH (high pH locks Zn) | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **B** | Immobile | Growing points, young leaves, fruit | Chlorosis then necrosis of tip | **Terminal bud dies**; hollow/corky stem; fruit cracking/corking | Distorted, brittle, thick young leaves | Brassica (hollow stem), apple (corking), tomato, sugar beet, celery | Ca deficiency; herbicide; frost damage | Soil hot-water-soluble B + tissue B; **narrow range — do not guess** | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **Cu** | Immobile | Young leaves | Chlorosis spreading over whole plant; dark green banding | Necrosis of leaf tips | Stunted, distorted, "whip-tail" in cereals | Cereals on organic/sandy soils, citrus, pecan | Zn deficiency; herbicide; lodging damage | Soil DTPA-Cu + tissue Cu | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **Mo** | Mobile-ish | Older leaves | General yellowing, marginal scorch resembling N | Marginal necrosis | Distortion; whiptail in brassica; poor pod set | Brassica, legumes, poinsettia | N deficiency; salinity | Soil pH (Mo unavailable at low pH) + tissue Mo; less than 0.1 kg/ha often enough | [AZ1609](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) |
| **Si** | Immobile (deposits where transpired) | Older/mature leaves first (not a deficiency symptom in most crops) | None characteristic | Increased susceptibility to fungal penetration and to lodging/abiotic stress | None | Rice, wheat, cucumber, sugarcane, horsetail-family | n/a — Si deficiency is expressed as *disease*, not as a leaf pattern | Soil/plant Si (acetate-buffer or 0.5 M HCl extraction); response trial | [Fauteux 2005](https://doi.org/10.1016/j.femsle.2005.06.034) |

**Read the last three columns as the actionable ones.** For every element, the "confirming test" exists because the visual key has a documented false-positive rate. Boron is the extreme case: deficiency and toxicity both produce marginal necrosis, and the window between them is narrow — never recommend B without a test.

### 1.3 Per-element notes (what the table cannot carry)

**Nitrogen.** O: uniform pale-green older leaves, thin stems, early senescence. I: N is re-mobilised to growing points, so the plant cannibalises oldest leaves. R: confirm with soil nitrate or tissue N *and* rule out waterlogging/root rot before adding N — Penn State lists overwatering and root rot as lookalikes for old-leaf yellowing ([Penn State](https://extension.psu.edu/diagnosing-poor-plant-health)). Contraindication: adding N to a waterlogged or root-rotted crop worsens the problem and can increase pest pressure (§2).

**Phosphorus.** O: dark green then purple/red on oldest leaves, stunted upright growth. I: P is mobile and structural in energy metabolism. R: **first check soil temperature** — cold soil produces identical purpling without any soil P shortage in maize and tomato. Lookalikes: Mg deficiency, virus reddening. Over-application risk: P accumulates and moves to water; it is the nutrient most often over-supplied on organic farms with manure history.

**Potassium.** O: marginal chlorosis → marginal scorch on oldest leaves. I: K is the dominant osmotic cation; deficiency collapses turgor and solute transport, and marginal tissue dies first. Iowa State documents K deficiency appearing in corn and soybean with characteristic old-leaf marginal symptoms and links severity to soil K status and dry surface soil ([Iowa State ICM](https://crops.extension.iastate.edu/encyclopedia/potassium-deficiency-symptoms-corn-and-soybean-what-can-we-do-about-them)). Critical lookalike: **salinity** produces a nearly identical marginal burn — measure EC before diagnosing K (see §1.4). Second lookalike: leafhopper hopperburn, which is patchy and follows insect distribution.

**Calcium.** O: necrotic curled tips of young leaves; in fruit, blossom-end rot (tomato/pepper), bitter pit (apple), tipburn (lettuce). I: Ca moves with the transpiration stream and is phloem-immobile; it is delivered to organs that transpire, so fruit and enclosed young leaves are structurally at risk even when soil Ca is adequate. R: **the fix is water relations, not gypsum.** Ohio State's classic blossom-end rot factsheet and the RHS both attribute the disorder to calcium not reaching the fruit — driven by fluctuating moisture, root damage or fast growth — rather than to a simple soil calcium shortage ([Ohio State HYG-3117](https://www11.maine.gov/dacf/php/gotpests/diseases/factsheets/blos-end-rot-ohio.pdf), [RHS](https://www.rhs.org.uk/problems/blossom-end-rot)). Contraindication: spraying Ca on fruit is weakly effective at best; the evidence supports irrigation consistency and root-health first.

**Magnesium.** O: interveinal chlorosis on oldest leaves, veins remain green, sharp boundary between green vein and yellow lamina. I: Mg is the central atom of chlorophyll and is mobile, so old leaves bleach first. R: confirm with soil Mg and tissue Mg; on acid soils, dolomitic lime addresses Mg and pH together. Lookalike: Fe deficiency — but Fe is on *young* leaves, and this single age check resolves most confusion.

**Sulfur.** O: uniform pale yellowing of **young** leaves, whole plant pale, no discrete lesions. I: S is a constituent of proteins and some secondary metabolites; it is poorly re-mobilised, hence young-leaf expression. R: BC's soil factsheet treats S deficiency as a real risk in low-organic-matter soils and links it to sulfate-S supply ([BC Ministry of Agriculture](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/600-series/631004-1_sulphur_deficiencies_in_central_bc.pdf)). Lookalike: N deficiency — the age axis separates them. Over-application: sulfate is mobile and acidifying; repeated gypsum/elemental S without need lowers pH.

**Iron.** O: interveinal chlorosis on youngest leaves, fine veins green, up to near-white in severe cases. I: Fe is required for chlorophyll synthesis and is immobile; high pH (bicarbonate) precipitates Fe in the apoplast, so the disorder is usually an *availability* problem, not an absolute soil shortage. R: confirm soil pH first; acidification and organic matter are the durable fixes, chelate sprays are symptom relief. Lookalike: Mn deficiency — Mn adds necrotic flecks; Fe does not.

**Manganese.** O: interveinal chlorosis with brown necrotic flecks on young/middle leaves. I: Mn is an enzyme cofactor (including in lignification and defence), immobile, and locked up at high pH or in over-limed soil. R: check pH and soil Mn; foliar Mn sulfate is symptom relief. Lookalike: ozone/pesticide flecking and thrips — both are patchy, Mn is symmetrical.

**Zinc.** O: interveinal chlorosis, short internodes, rosetting, small leaves. I: Zn is required for auxin (IAA) synthesis, so shortage shows as internode collapse before colour change. R: high pH and high P both reduce Zn availability; confirm with tissue Zn. Lookalike: phenoxy herbicide drift produces twisted, strapped leaves — but drift is directional and follows a field edge, whereas Zn is uniform.

**Boron.** O: death of the terminal bud, distorted brittle young leaves, hollow or corky stems, cracked/corky fruit. I: B cross-links cell-wall pectin; meristems fail first. R: **test before treating** — the deficiency-toxicity window is the narrowest of any micronutrient, and toxicity is marginal necrosis that looks like K deficiency or salinity. Lookalikes: Ca deficiency, frost, herbicide.

**Copper.** O: young-leaf chlorosis progressing to whole-plant pallor, distortion, "whip-tail" in cereals. I: Cu is a component of plastocyanin and of lignification enzymes. R: deficiency is mostly a sandy/organic-soil and high-pH problem; confirm with DTPA-Cu. Contraindication: Cu accumulates in soil and is toxic to soil biota and earthworms — treat as a last resort, not a routine spray.

**Molybdenum.** O: older-leaf yellowing and marginal scorch that mimics N deficiency; whiptail in brassica. I: Mo is required for nitrate reductase, so shortage produces functional N deficiency. R: Mo availability collapses at low pH, so **lime is usually the fix**, not Mo fertiliser. Lookalike: N deficiency (indistinguishable from the leaf alone).

**Silicon.** O: no deficiency pattern; the plant simply becomes more penetrable and less stress-tolerant. I: polymerised Si in the epidermis and cell wall raises the mechanical barrier and primes defence (see §2). R: relevant to rice, wheat, cucumber, sugarcane; not a routine input for most dicots. Note that Si is not classified as essential for all plants, which is why deficiency is defined by response, not by a critical tissue level.

### 1.4 pH effects

**O:** symptoms are *not* a pH signature — they are the signature of whichever nutrient the pH has locked up or released. Acid soil (pH < 5.5) typically produces Mo, Ca and Mg deficiency, Mn and Al toxicity, and poor rhizobia. Alkaline/calcareous soil (pH > 7.5) typically produces Fe, Mn, Zn, Cu and B deficiency. **I:** pH changes solubility and charge, not supply. **R:** measure pH before treating any micronutrient deficiency; the British Columbia factsheet makes the point that crops grow well across a wide range of nutrient ratios "as long as pH is suitable and nutrients are not deficient" ([BC nutrient ratios](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/nutrient_ratios.pdf)). Liming also has a disease dimension: it raises pH and Ca saturation, which suppress clubroot and some wilts but can *increase* potato scab — so pH management is crop-specific, not universally "raise it". `unverified` on the scab/clubroot specifics beyond the general extension consensus.

### 1.5 Salinity / EC

**O:** marginal leaf burn and necrosis starting at the oldest leaves, stunting, wilting at midday despite wet soil, "firing" of leaf edges, white crust on the surface. **I:** osmotic drought — the plant cannot take up water against a concentrated soil solution — plus specific ion toxicity (Na, Cl) that accumulates at leaf margins. **R:** measure soil EC (saturated paste or 1:5) and irrigation-water EC; leach with good water if drainage allows; stop adding manure/compost before diagnosing a nutrient problem. Cornell's salt-damage factsheet is the reference for the symptom set ([Cornell](http://hort.cornell.edu/gardening/soil/salts.pdf)). **Critical discriminator:** K deficiency and salinity burn are near-identical on a photograph; EC is the only cheap way to tell them apart.

### 1.6 Waterlogging / hypoxia

**O:** yellowing that starts low and moves up, wilting in wet soil, epinasty (downward-curling petioles), leaf drop, brown soft roots, and a smell of sulfide. **I:** roots short of oxygen cannot respire to power ion uptake, so the shoot behaves as if every nutrient is deficient — classically N, but also K and Fe. **R:** the leaf is the wrong place to intervene; drain, raise beds, break compaction, add organic matter for structure, and stop fertilising. RHS treats waterlogging as a root-environment problem whose shoot symptoms mimic drought and deficiency ([RHS](https://www.rhs.org.uk/soil-composts-mulches/waterlogging-flooding)). **Lookalike cascade:** waterlogging → root rot (*Phytophthora*, *Pythium*, *Fusarium*) → the same yellowing, now with a pathogen. Section 2 covers why excess water is a disease predisposer, not just a nutrient problem.

### 1.7 Drought and heat

**O:** scorch at leaf margins and between veins on the *upper, most-exposed* leaves, leaf rolling, smaller leaves, flower/fruit abortion, and in fruit — sunscald. **I:** stomatal closure stops transpiration, so the transpiration stream that delivers Ca stops too; this is why drought or irregular irrigation produces Ca-deficiency symptoms at the fruit even when soil Ca is fine. **R:** mulch, shade cloth, drip with consistent scheduling; do not read drought scorch as K deficiency. SDSU's factsheet distinguishes leaf scorch (environmental) from disease and from sunscald ([SDSU](https://extension.sdstate.edu/leaf-scorch-and-sunscald-garden)).

### 1.8 Cold

**O:** in the field, pale water-soaked bands, purpling (P-like) on young leaves, "cold shock" wilting; in storage or transit, brown/grey surface discoloration, pitting, water-soaked collapse. **I:** cold slows membrane transport and P uptake, and damages membranes directly. **R:** distinguish from disease by *distribution* (whole exposed face of the planting, no lesion margin, no sporulation) and by recovery after warming. Penn State lists cold injury under dark-green water-soaked limp leaves and under leaf blackening ([Penn State](https://extension.psu.edu/diagnosing-poor-plant-health)).

### 1.9 Herbicide drift and residue

**O:** distortion and strapping (phenoxy/benzoic acids), epinasty and twisted stems, bleaching (HPPD/ carotenoid inhibitors), interveinal chlorosis/necrosis (PSII inhibitors), and — importantly — **a spatial gradient**. Symptoms follow a field edge, a road, a sprayer pass, or a compost/manure source. **I:** growth-regulator herbicides act at very low doses and are not metabolised quickly; aminopyralid/clopyralid residues survive composting and pass through manure. **R:** map the pattern before blaming a nutrient; check compost/manure/straw provenance; report suspected drift. Virginia Cooperative Extension documents the injury patterns and the residue pathway ([VCE](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/40815cda-9f5b-44e7-af0d-91467f17c64c/content)). **Engine note:** a single leaf cannot distinguish herbicide from virus; the *pattern across plants* can.

### 1.10 Oedema (edema)

**O:** small, raised, corky or blister-like bumps, usually on the **underside** of leaves, sometimes coalescing into crusty patches; most common indoors, in tunnels, and on susceptible species (tomato, pepper, cabbage, ivy geranium, sweet potato). **I:** not a pathogen and not a nutrient deficiency — roots absorb water faster than leaves transpire, cells swell and burst, and the corky tissue is the healing response. **R:** increase transpiration (air movement, lower humidity, more light), reduce waterlogging, avoid over-watering in cool cloudy weather; do not spray fungicide. The Connecticut Agricultural Experiment Station factsheet is the standard reference ([CAES](https://portal.ct.gov/-/media/caes/documents/publications/fact_sheets/plant_pathology_and_ecology/edema.pdf)). **Lookalike:** rust pustules and scale — rust spores rub off, oedema does not.

### 1.11 Sunscald

**O:** bleached, papery, white-to-tan patches on the sun-exposed side of fruit or on exposed bark; a sharp boundary between dead and healthy tissue; no lesion margin, no sporulation. **I:** direct radiant heating kills tissue; it follows defoliation (disease, hail, over-pruning, insect feeding). **R:** do not remove foliage that shades fruit; manage the defoliating disease instead. UMD's factsheet covers vegetables and notes that sunscald follows loss of canopy ([UMD Extension](https://www.extension.umd.edu/resource/sunscald-vegetables)). **Lookalike:** late blight and anthracnose lesions are sunken with a defined margin and sporulate in humid conditions; sunscald is dry and papery.
---

## 2. Mineral nutrition ↔ pest and disease resistance

### 2.1 What the umbrella reviews actually conclude

The most useful single statement for a diagnostic engine comes from a 2022 review of the field: plant mineral nutrition has a "significant impact on the host-pathogen axis", but the effects are nutrient-specific and frequently opposite in direction — nitrogen can *reduce* physical defence and antimicrobial compound production while alleviating some defence enzyme responses, potassium can raise polyphenolic concentrations that matter in defence, and phosphorus has no clearly distinguished role although high P may increase some diseases ([Frontiers in Plant Science 2022, doi:10.3389/fpls.2022.883970](https://doi.org/10.3389/fpls.2022.883970)).

That sentence is the whole argument for restraint. Nutrition is a **modifier** of resistance, not a substitute for it. The practical rule that follows: **correct deficiencies and avoid excesses; do not "fertilise for immunity".**

### 2.2 Claim-by-claim evidence table

| # | Claim | Direction / mechanism | Grade | What the evidence does *not* show | Key sources |
|---|---|---|---|---|---|
| 1 | Excess N increases aphid and other phloem-feeder performance | N raises soluble N in phloem, improving fecundity and development; also produces soft, thin-walled tissue | **M** | That N *alone* causes outbreaks; natural enemies and weather usually dominate | [Frontiers 2022](https://doi.org/10.3389/fpls.2022.883970); [CSANR on Brix](https://csanr.wsu.edu/unraveling-the-brix-insect-story/) |
| 2 | Excess N increases powdery mildew and many necrotrophs | Lush, dense, shaded canopy; thinner cuticle; delayed maturity | **M** | That reducing N below optimum is safe — yield and other diseases suffer | [Frontiers 2022](https://doi.org/10.3389/fpls.2022.883970) |
| 3 | Adequate K reduces mite and thrips damage | K maintains turgor and epidermal integrity; supports phenol/alkaloid synthesis | **L–M** | A consistent, quantified field effect across crops; most support is correlational or glasshouse | [IJMS 2013, doi:10.3390/ijms14047370](https://doi.org/10.3390/ijms14047370) |
| 4 | Ca strengthens cell walls and reduces bacterial soft rots / fruit rots | Ca cross-links pectin in the middle lamella; low apoplastic Ca permits maceration by pectolytic enzymes | **M** (mechanism) / **L** (field treatment) | That calcium sprays control rots in the field; the strongest practical lever is water relations and handling | [Ohio State HYG-3117](https://www11.maine.gov/dacf/php/gotpests/diseases/factsheets/blos-end-rot-ohio.pdf); [RHS](https://www.rhs.org.uk/problems/blossom-end-rot) |
| 5 | Si reduces powdery mildew (cucumber, wheat) and rice blast | Polymerised Si in epidermis/cell wall; callose and phenolic deposition at penetration sites; primed defence | **S** (for these pathosystems) | That Si helps every crop — dicots vary hugely and many soils already supply enough | [Fauteux 2005](https://doi.org/10.1016/j.femsle.2005.06.034); [Van Bockhaven 2013](https://doi.org/10.1093/jxb/ers329); [Bélanger 2003](https://doi.org/10.1094/PHYTO.2003.93.4.402) |
| 6 | Si reduces insect damage | Mandible wear, reduced digestibility, induced defences | **L–M** | Broad field control; effects are species-specific | [Reynolds 2009](https://doi.org/10.1111/j.1744-7348.2009.00348.x) |
| 7 | Micronutrients (Mn, Zn, Cu, B) support defence enzymes and SAR | Mn/Zn/Cu are cofactors for SOD, POD, PPO, PAL; B in cell walls; micronutrient deficiency impairs HR and PR-protein expression | **M** (mechanism) / **L** (disease control in field) | That micronutrient sprays are a disease control tactic; they are a deficiency correction | [Frontiers 2022](https://doi.org/10.3389/fpls.2022.883970) |
| 8 | Soil pH drives root-rot severity | pH determines *Phytophthora*/*Pythium* vs *Fusarium*/*Streptomyces* competitiveness, and Ca availability | **M** | One universally "right" pH — it is pathosystem- and crop-specific (liming suppresses clubroot, can worsen potato scab) | [BC nutrient ratios](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/nutrient_ratios.pdf) |
| 9 | Mycorrhizae induce systemic resistance | AMF colonisation primes jasmonate/ethylene-dependent defences and competes for infection sites | **M** (glasshouse, multiple pathosystems) | Reliable field disease control; benefits depend on species match, soil P and existing inoculum | [AMF biocontrol review 2022](https://doi.org/10.3390/microorganisms10071266) |
| 10 | *Trichoderma* induces resistance and antagonises pathogens | Root colonisation → ISR; mycoparasitism; competition | **M** | Consistent field efficacy across soils; strain and formulation matter enormously | [Harman 2004](https://doi.org/10.1038/nrmicro797) |
| 11 | *Bacillus* spp. elicit ISR | Lipopeptides (surfactin, fengycin) and other elicitors trigger ISR; also antibiosis and competition | **M** | That any *Bacillus* product works — strain specificity is the dominant variable | [Kloepper 2004](https://doi.org/10.1094/PHYTO.2004.94.11.1259) |
| 12 | Compost and compost tea suppress disease | Competition, antibiosis, ISR, improved soil structure | **L** for tea; **M** for compost as a soil-health practice | Consistent, predictable disease control from tea — see §5.4 | [Phytopathology 2004, doi:10.1094/PHYTO.2004.94.11.1156](https://doi.org/10.1094/PHYTO.2004.94.11.1156) |
| 13 | High Brix sap predicts pest resistance | — | **A** (not established) | Any predictive relationship; see §5.1 | [CSANR](https://csanr.wsu.edu/unraveling-the-brix-insect-story/) |

### 2.3 Contested and commonly overstated claims (flag these in the engine)

**Overstated: "balanced soil minerals make plants immune."** The mechanism exists at the margin (a severely deficient plant is a susceptible plant), but field epidemics are driven by inoculum, weather and canopy microclimate. Base-cation balancing specifically has been examined and not supported as a yield- or health-determining framework: BC's factsheet states that worldwide research "has not found consistent evidence to support nutrient ratios as the main guide for fertilizer decisions", that crops grow well across a wide range of ratios provided pH is suitable and nutrients are adequate, and that chasing ratios can produce "costly, impractical, or even harmful" application rates ([BC](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/nutrient_ratios.pdf)).

**Contested: N and aphids.** The direction (more N → more aphids) is well supported for phloem feeders, but the CSANR analysis makes the crucial counterpoint: insect responses to plant condition split by feeding guild, and the older "insects don't attack healthy plants" framing is contradicted by the plant-vigour hypothesis, under which some herbivores prefer vigorous, high-N plants. So *both* "stressed plants attract pests" and "lush plants attract pests" are true for different insects — which is exactly why no single index predicts pest pressure ([CSANR](https://csanr.wsu.edu/unraveling-the-brix-insect-story/)).

**Contested: Ca sprays for fruit rots.** Calcium is genuinely important to wall integrity, but the field evidence for spraying Ca to control blossom-end rot or bacterial soft rot is weak because the constraint is delivery, not supply. Extension guidance for blossom-end rot centres on irrigation consistency and root health ([Ohio State](https://www11.maine.gov/dacf/php/gotpests/diseases/factsheets/blos-end-rot-ohio.pdf)).

**Contested: Si for everything.** Si is the best-supported nutrient-resistance story in the document — but only for Si-accumulating crops. Rice, wheat and cucumber respond strongly; tomato, brassica and most legumes accumulate little and show small or no response. Recommending Si universally is a category error.

**Not supported: K as an insecticide.** K deficiency correlates with pest damage, but there is no good field evidence that supra-optimal K reduces mite or thrips populations. The realistic claim is "don't let K run low".

### 2.4 How this changes the recommendation logic

1. **Deficiency first, excess second, immunity never.** If tissue or soil shows deficiency, correct it — the resistance benefit is a side effect. If levels are adequate or high, adding more is at best neutral and often harmful.
2. **The disease triangle beats the nutrient.** A correct nutrient status with a susceptible cultivar, dense canopy and wet weather still produces an epidemic.
3. **Prefer durable levers** (pH, organic matter, drainage, rotation, cultivar) over purchased inputs (foliar chelates, microbial products) — the former change the environment the pathogen experiences; the latter change one plant process for a few weeks.

---

## 3. Organic / regenerative correction protocols

### 3.1 Design rules for every protocol

- **Diagnose before dosing.** Every protocol below assumes a soil test, tissue test, pH, or EC that supports the diagnosis. Boron, copper, Mn and Mo are the ones where dosing without a test causes lasting harm.
- **One variable at a time.** Change one thing per season where possible, or you learn nothing.
- **Rates are ranges, not prescriptions.** The numbers below are commonly cited field ranges; where I could not verify them against a fetched source they are marked `unverified`. Always override with a soil test recommendation and the product label.
- **Organic certification is a legal status, not a safety status.** In the US, allowed and prohibited substances are listed in [7 CFR 205.601](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-I/subchapter-M/part-205/subpart-I/section-205.601) (synthetics allowed) and 205.602 (nonsynthetics prohibited). Several interesting details follow directly from that text and are worth encoding:
  - **Potassium bicarbonate** and **elemental sulfur** are allowed for disease control; **fixed coppers** and **copper sulfate** are allowed but "must be used in a manner that minimizes accumulation of copper in the soil".
  - **Magnesium sulfate (Epsom salt)** is allowed only "with a documented soil deficiency".
  - **Micronutrients** are allowed only where "deficiency must be documented by soil or tissue testing or other documented and verifiable method", and products made from nitrates or chlorides are not allowed.
  - **Aqueous potassium silicate** is allowed as a disease-control input (Si source).
  - **Insecticidal soaps**, **horticultural oils** and **sticky traps** are allowed.
  - **Boric acid** is allowed only for structural pest control, not for crops.
  - EU (2018/848) and Australian organic standards have different annexes; a product legal in the US may not be legal elsewhere. `unverified` for specific EU/AU listings — check the certifier.

### 3.2 Material selection table

| Material | Supplies / does | Typical range (verify locally) | Timing | Over-application risk | Organic status (US) | Evidence |
|---|---|---|---|---|---|---|
| **Compost (mature)** | OM, slow N-P-K, microbial diversity, structure | 5–20 t/ha dry matter `unverified`; 1–3 cm topdress in beds | Autumn or 2–4 weeks pre-plant | P and K accumulation; salt load; herbicide residue in feedstock | Allowed (feedstock rules apply) | **M** for soil health; **L** for disease suppression |
| **Manure (aged/composted)** | N, P, K, OM | 5–15 t/ha `unverified`; never fresh on edible crops | 60–120 days before harvest (food-safety interval) | Nitrate leaching, P saturation, salts, *E. coli*/Salmonella, aminopyralid residues | Allowed with 90/120-day interval rules | **M** for supply; **L** for disease |
| **Mulch (straw, hay, woodchip)** | Moisture buffering, weed suppression, soil biology, splash reduction | 5–10 cm depth | Any time; avoid burying crowns | N tie-up with uncomposted high-C material; slug and rodent habitat; herbicide residues in straw | Allowed | **M** (splash-dispersed disease, moisture) |
| **Cover crops / green manure** | N fixation, biomass, biofumigation (brassica), nematode suppression (marigold, sorghum-sudan) | Species-dependent; terminate at flowering | Between cash crops | Water use; N immobilisation if terminated late and incorporated high-C; brassica biofumigation is inconsistent | Allowed | **M–S** for soil function; **L–M** for specific disease suppression |
| **Kelp / seaweed extract** | Cytokinins, betaines, trace minerals, biostimulant | 0.5–2 L/ha foliar `unverified`; 2–5 kg/ha soluble powder | Vegetative growth, stress periods | Little direct toxicity; over-claiming is the main risk; salt content of crude products | Allowed (aquatic plant extracts, extraction restricted) | **L–M**: biostimulant effects real but small and variable; disease claims weak |
| **Rock phosphate** | Slow P, Ca | 500–2000 kg/ha `unverified` | Autumn, with compost; needs acidity and biology to solubilise | Very slow; Cd/F contamination varies by deposit; ineffective on high-pH soil | Allowed | **M** for supply on acid soils; **L** as a quick fix |
| **Greensand (glauconite)** | K, Fe, trace | 500–2000 kg/ha `unverified` | Autumn | Very slow release; largely ineffective as a rescue | Allowed | **L** — mostly a long-term soil-conditioning claim |
| **Gypsum (CaSO₄)** | Ca without pH change; improves sodic soil structure; supplies S | 1–5 t/ha `unverified` | Autumn/winter | Does **not** raise pH; can leach Mg; no benefit where Ca is adequate | Allowed | **M** for sodic soils; **A–L** for blossom-end rot (does not fix delivery) |
| **Lime — calcitic (CaCO₃)** | Ca, raises pH | 1–5 t/ha by buffer-pH test `unverified` | Autumn, 2–3 months before planting | Over-liming → Fe/Mn/Zn/B lock-up, potato scab | Allowed | **S** for pH; **M** for clubroot suppression |
| **Lime — dolomitic (CaMg(CO₃)₂)** | Ca + Mg, raises pH | as above | Autumn | Same as calcitic; Mg can accumulate | Allowed | **S** for pH+Mg |
| **Elemental sulfur** | Lowers pH; S nutrition; fungicide (powdery mildew) | 100–500 kg/ha to lower pH `unverified`; fungicide per label | Autumn for pH (slow, microbial); spray for mildew | Soil acidification is hard to reverse; can burn foliage; incompatible with some oils | Allowed (soil amendment + disease control) | **S** for acidification; **M** for powdery mildew |
| **Borax / borate** | B | **Only with a test.** 5–20 kg borax/ha is a common range `unverified`; foliar 0.1–0.25% `unverified` | Pre-plant incorporated, or foliar at early growth | **Narrow window — toxicity at ~2× deficiency dose; marginal necrosis, stunting** | Boric acid restricted to structural use; borate fertilisers allowed as micronutrient with documented deficiency | **M** for correcting tested deficiency; **unsafe to guess** |
| **Zn / Mn / Fe chelates** | Micronutrient | Foliar per label; soil Fe-EDDHA 5–20 kg/ha `unverified` | Foliar: young tissue, early; soil: pre-plant | Fe-EDTA ineffective above pH 7 (use EDDHA); Mn/Zn soil application largely wasted at high pH | Allowed as micronutrients with documented deficiency; nitrate/chloride forms prohibited | **M** for symptom relief; **L** for durable correction |
| **Wood ash** | K, Ca, Mg, raises pH, some P | 1–3 t/ha `unverified`, and only where pH is low | Autumn | Very alkaline; can push pH too high; heavy metals and PAH vary with source; do not use ash from treated/painted wood | Allowed (nonsynthetic) but check certifier on source | **M** for K/pH on acid soils; **L** as general fertiliser |
| **Biochar** | C sequestration, CEC, water holding, microbial habitat | 5–20 t/ha `unverified` | Incorporate, ideally charged with compost/manure | Fresh biochar can adsorb nutrients and reduce efficacy; dust; variable feedstock quality | Allowed (no synthetic additives) | **L–M** for soil function; **L** for disease suppression |
| **Mycorrhizal inoculants** | P uptake, drought tolerance, ISR | Per product; 5–20 kg/ha carrier `unverified` | At planting, onto roots | Ineffective where soil P is high or natives are present; wrong species = no benefit | Allowed | **M** for P uptake in deficient soils; **L** for disease |
| **Trichoderma inoculants** | Antagonism, ISR, growth promotion | Per product | Seed/transplant/soil at planting | Strain-specific; some strains are opportunistic on seedlings in cold wet soil | Allowed | **M** for selected pathosystems |
| **Bacillus inoculants** | ISR, antibiosis, competition | Per product | Soil drench/seed treatment | Strain-specific; inconsistent field results | Allowed | **M** for selected pathosystems |
| **Potassium silicate** | Si | Foliar 0.1–0.5% `unverified`; soil per label | Repeated through vegetative growth | Alkaline; can burn; only useful for Si-responsive crops | Allowed as disease control | **S** for Si-responsive crops (rice, wheat, cucumber) |
| **Potassium bicarbonate** | Fungicide (pH/ionic disruption of spores) | 5–10 kg/ha `unverified`; per label | Preventative, repeated 7–10 days | Can burn foliage in heat; no systemic action; resistance risk low but efficacy moderate | Allowed | **M** for powdery mildew; **L** for downy mildews |

### 3.3 Conditional protocols by diagnosed condition

**N deficiency.** Fix the *cause* before the *supply*: check drainage, root health, and whether the crop is simply past the point where N uptake is possible. Then: compost/manure at agronomic rates, legume cover crop in the rotation, and a fast organic N source (fish emulsion, alfalfa meal, feather meal) for the current crop. Do not push N on a canopy that is already dense — that trades a deficiency for aphids and mildew.

**P deficiency.** On acid soils, rock phosphate plus compost plus time; on neutral/alkaline soils rock phosphate is close to useless and the realistic options are compost, manure history, and mycorrhizae. Cold-soil purpling is not P deficiency — warm the soil or wait.

**K deficiency.** Compost, wood ash (if pH allows), greensand (slow), and kelp (small amounts). Check EC first: if the field is saline, adding K salts makes it worse.

**Mg deficiency.** If pH is low, dolomitic lime is the double-purpose fix. If pH is adequate, Epsom salt is legal in the US only with documented deficiency (7 CFR 205.601) and should be used as a targeted correction, not a tonic. High K and high Ca both antagonise Mg — look at the ratio, not just the Mg number.

**Ca deficiency** (leaf tipburn, blossom-end rot, bitter pit). **Do not lead with gypsum or Ca sprays.** Lead with irrigation consistency, mulch, avoiding root damage, and reducing N-driven growth flushes. Gypsum is for sodic soil structure; lime is for pH; neither reliably puts Ca into a fruit.

**S deficiency.** Gypsum or elemental S on low-OM soils; elemental S also acidifies, which may be desirable or not. Manure and compost supply S.

**Fe/Mn/Zn deficiency on high-pH soil.** The durable fix is acidification (elemental S, organic matter, acidifying fertilisers) plus choosing tolerant rootstocks/cultivars. Chelates are symptom relief: Fe-EDDHA (not EDTA) above pH 7; Mn and Zn foliar, because soil application is wasted at high pH.

**B deficiency.** Only with a test. Borax incorporated pre-plant for a soil correction, or a dilute foliar spray for a confirmed in-season shortage. Never side-dress borax by eye.

**Cu/Mo deficiency.** Mo: lime first (low pH is the usual cause), then a tiny amount of Mo if needed. Cu: correct only on tested deficiency; Cu accumulates and harms soil biology.

**Si responsiveness** (rice, wheat, cucumber, sugarcane). Potassium silicate or slag-based Si at label rates, applied early and repeatedly, because Si is deposited where and when the leaf grows.

**Salinity/EC.** Leach, improve drainage, switch to less salty inputs, mulch to reduce evaporation, and stop manure applications until EC is back in range. Do not "feed through" salinity.

**Waterlogging.** Drainage (surface and subsurface), raised beds, cover crops with deep taproots, reduced traffic, and no N until the roots are working again.

**Herbicide residue.** Stop importing the source (compost, manure, straw, hay). Grow a bioassay (beans, peas, tomato) in the suspect material before spreading it. There is no soil amendment that reliably remediates aminopyralid/clopyralid — time and microbial breakdown are the only routes.

**Oedema.** Environmental, not nutritional: air movement, lower humidity, better light, less water in cool weather.

**Sunscald.** Maintain canopy; do not over-defoliate; shade cloth on exposed fruit; manage the defoliating disease.

### 3.4 What "regenerative" does and does not buy you

The practices with the strongest evidence are the ones that change soil *function*: organic matter and aggregation, infiltration, biological activity, and nutrient cycling. The practices with the weakest evidence for **disease control specifically** are the purchased biological and botanical inputs, where efficacy is strain-, dose-, crop- and weather-dependent. That is not a reason to avoid them; it is a reason to use them as part of a system and to evaluate them on your own farm rather than trusting a label claim.
---

## 4. Pest and disease profiles with organic protocols

### 4.0 How to read these profiles

Each profile follows the same shape: **O** = recognition signs; **C** = conditions/lifecycle; **P** = predisposing mineral, soil or biological factors (this is where nutrition enters, and it is graded because most of these links are inference, not proof); **K** = cultural/physical; **B** = biological; **I** = permitted low-risk inputs; **X** = remove plants / seek expert help trigger; **S** = source.

Organic status of inputs is US-centric ([7 CFR 205.601](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-I/subchapter-M/part-205/subpart-I/section-205.601)); fixed copper and copper sulfate are allowed but must minimise soil accumulation, and copper is toxic to earthworms and aquatic life. **Copper and sulfur both have real non-target costs** — they are permitted, not harmless.

### 4.1 Tomato

**4.1.1 Early blight — *Alternaria solani***
**O:** small black/brown spots 6–12 mm on older leaves first, leathery with **concentric rings**; fruit spots sunken and dry, often near the calyx. **C:** survives on infected tomato/potato residue and nightshade weeds; spread by wind and splash; needs free moisture; worst in cool humid spells after rain. **P:** (I, L) K and N imbalance and premature senescence shorten leaf life and increase susceptibility; the strongest predisposing factor is inoculum plus leaf wetness. **K:** rotate ≥2 years away from solanaceae, bury/remove residue, stake and prune for airflow, drip not overhead. **B:** *Bacillus subtilis* products are listed for suppression. **I:** fixed copper (# organic-acceptable), *B. subtilis*, potassium bicarbonate for mild pressure; copper resistance is a real risk with repeated use. **X:** if lesions are on fruit and spreading despite removal of infected leaves, the crop is an epidemic source — remove and destroy. **S:** [UC IPM tomato early blight](https://ipm.ucanr.edu/agriculture/tomato/early-blight/).

**4.1.2 Late blight — *Phytophthora infestans***
**O:** irregular water-soaked greasy grey-green lesions enlarging fast; in humid conditions a **white fuzzy sporulation on the underside**; stems and fruit turn brown and firm; the whole planting can collapse in days. **C:** airborne sporangia, cool (15–22 °C) wet weather, free water on leaves; infected tubers and cull piles are the inoculum. **P:** (I, M) excessive N and dense canopy raise humidity in the canopy; Ca/K nutrition affects tissue robustness but does not stop an epidemic. **K:** destroy cull piles and volunteers, avoid overhead irrigation, increase airflow, harvest promptly, monitor weather-driven forecasts. **B:** limited; *B. subtilis* is suppressive at best. **I:** fixed copper is the main permitted protectant and is only partially effective; apply before infection events. **X:** confirmed late blight at any scale → notify/consult extension; destroy infected plants, do not compost. **S:** [UC IPM tomato late blight](https://ipm.ucanr.edu/agriculture/tomato/late-blight/).

**4.1.3 Bacterial spot — *Xanthomonas* spp.**
**O:** small (2–3 mm) dark water-soaked spots with a yellow halo, more numerous on younger leaves; fruit shows raised scabby spots. **C:** seed- and debris-borne; driven by warm wet weather and splash; spreads explosively in transplant houses. **P:** (I, L) Ca and K sufficiency support membrane and wall integrity; excess N makes softer tissue. **K:** certified/pelleted seed, hot-water seed treatment, rotate, avoid working wet, drip irrigation, copper-resistant varieties. **B:** copper + *Bacillus* combinations are used but resistance is common. **I:** fixed copper (with resistance management), copper-mancozeb is **not** organic. **X:** if transplants show streaks and wilting, discard the tray. **S:** [UC IPM tomato bacterial spot](https://ipm.ucanr.edu/agriculture/tomato/bacterial-spot/).

**4.1.4 Bacterial speck — *Pseudomonas syringae* pv. *tomato***
**O:** very small black specks with a yellow halo, dense on leaflets; fruit shows tiny raised specks. **C:** cool (18–24 °C) wet weather, splash dispersal, seed-borne. **P:** (I, L) as for bacterial spot; cold wet soils and slow growth worsen it. **K:** clean seed, rotation, avoid overhead water, remove debris. **I:** copper is only marginally effective and selects resistance. **X:** rarely warrants destruction; if it is on transplants every season, change the seed source. **S:** [UC IPM tomato bacterial speck](https://ipm.ucanr.edu/agriculture/tomato/bacterial-speck/).

**4.1.5 Fusarium wilt — *Fusarium oxysporum* f. sp. *lycopersici***
**O:** **one-sided** yellowing of lower leaves, then wilting; a brown vascular ring in the stem; plants decline from the base up. **C:** soil-borne, persists for years, enters through roots and wounds; favoured by warm soil. **P:** (I, M) low pH and poor Ca nutrition are associated with higher fusarium severity in several systems; root-knot nematode damage opens entry points. **K:** resistant varieties (the only reliable control), long rotation with non-hosts, solarisation, remove and destroy plants, avoid root injury. **B:** *Trichoderma* and *Bacillus* have shown suppression in trials, inconsistently in the field. **I:** none reliable once infected. **X:** remove wilted plants immediately, including roots. **S:** [UC IPM tomato fusarium wilt](https://ipm.ucanr.edu/agriculture/tomato/fusarium-wilt/).

**4.1.6 Tomato yellow leaf curl virus (TYLCV)**
**O:** upward curling and yellowing of leaflet margins, small leaves, stunting, flower drop; no lesions. **C:** vectored by **whitefly (*Bemisia tabaci*)**, not by seed or soil. **P:** (I, L) lush N-driven growth supports larger whitefly populations. **K:** virus-free transplants, reflective mulches, physical exclusion (mesh), weed hosts removal, resistant/tolerant varieties. **B:** *Encarsia*/*Eretmocerus* parasitoids and predators help but do not stop virus spread. **I:** insecticidal soap and horticultural oil for nymphs; yellow sticky traps for monitoring. **X:** infected plants are permanent sources — remove. **S:** [UC IPM TYLCV](https://ipm.ucanr.edu/agriculture/tomato/tomato-yellow-leaf-curl/), [UC IPM whiteflies](https://ipm.ucanr.edu/agriculture/tomato/whiteflies/).

**4.1.7 Tomato fruitworm — *Helicoverpa zea***
**O:** circular entry holes in fruit, often near the stem, with frass; larvae may be inside; secondary rots follow. **C:** moths lay on flowers/young fruit; multiple generations; wider host range (maize, peppers). **P:** (I, L) no strong mineral link; dense canopies and staggered plantings concentrate egg-laying. **K:** monitor with pheromone traps, handpick, destroy infested fruit, avoid late plantings adjacent to maize. **B:** *Trichogramma* releases, *Bacillus thuringiensis* subsp. *kurstaki* for young larvae, entomopathogenic nematodes for soil stages. **I:** Bt (organic-allowed), spinosad (check certifier), neem for neonates. **X:** >5 % fruit infestation with larvae inside → treat or terminate the block. **S:** [UC IPM tomato fruitworm](https://ipm.ucanr.edu/agriculture/tomato/tomato-fruitworm/).

### 4.2 Potato

**4.2.1 Late blight** — same pathogen and biology as 4.1.2, but tuber-borne: infected tubers rot and infect the next crop. **O:** leaf lesions as above; tubers show reddish-brown dry rot. **K:** certified seed, destroy culls, hill well, harvest in dry conditions, cut foliage 2–3 weeks before harvest if blight is present. **I:** copper protectants; no organic systemic. **X:** confirmed blight in stored tubers → do not save seed. **S:** [UC IPM potato late blight](https://ipm.ucanr.edu/agriculture/potato/late-blight/).

**4.2.2 Early blight** — *Alternaria solani*; concentric brown lesions on older leaves, defoliation reduces tuber bulking. **P:** (I, M) N and K stress accelerates senescence and increases severity — this is one of the better-supported nutrition-disease links in potato. **K:** rotation, adequate but not excessive N, irrigation management, destroy residue. **I:** copper, *B. subtilis*. **S:** [UC IPM potato early blight](https://ipm.ucanr.edu/agriculture/potato/early-blight/).

**4.2.3 Common scab — *Streptomyces* spp.**
**O:** corky, raised or pitted brown lesions on tuber surfaces; no leaf symptoms. **C:** soil-borne; favoured by **near-neutral to alkaline pH, dry soil at tuber initiation, fresh manure and undecomposed organic matter**. **P:** (I, M) pH is the dominant lever; fresh manure and high Ca can increase scab. **K:** use scab-resistant varieties, keep pH **5.0–5.5** for scab-prone land (this conflicts with clubroot management — decide per field), green manure crops (buckwheat, canola, mustard) before potatoes, avoid fresh manure, irrigate at tuber initiation. **B:** suppressive green manures and *Streptomyces* antagonists are researched but not reliable. **I:** elemental sulfur to acidify; **do not lime potato land**. **X:** >10 % tubers with deep pitting → rotate out of potatoes for 3+ years. **S:** [UC IPM potato common scab](https://ipm.ucanr.edu/agriculture/potato/common-scab/).

### 4.3 Pepper

**4.3.1 Phytophthora blight — *Phytophthora capsici***
**O:** rapid wilting with a dark girdling lesion at the soil line; white mould on the stem base in humid weather; fruit with white fuzzy rot. **C:** water mould — needs saturated soil and free water; spreads with surface water and equipment; survives years as oospores. **P:** (I, M) **poor drainage and over-irrigation are the true causes**; Ca nutrition does not rescue it. **K:** plant on raised beds, never irrigate across a slope, rotate ≥3 years with non-hosts (cereals), clean equipment, remove infected plants with roots. **B:** limited; *Trichoderma* and compost amendments show suppression in some trials. **I:** copper is weak; potassium phosphite is **not organic** in the US. **X:** wilting plants in a block → remove immediately and stop moving water through it. **S:** [BC Ministry of Agriculture, Phytophthora blight of cucurbits and pepper](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/animal-and-crops/plant-health/disease-factsheets/field-vegetables/phytophthora_blight_of_cucurbits_and_pepper.pdf).

### 4.4 Cucurbits

**4.4.1 Powdery mildew — *Podosphaera xanthii* / *Erysiphe cichoracearum***
**O:** white powdery patches on upper leaf surfaces, yellowing underneath, early senescence. **C:** does **not** need free water; warm days, cool nights, dense shade; wind-borne. **P:** (I, M) excess N and dense canopy favour it; **Si reduces severity in cucumber** — the best-documented Si-dicot case. **K:** resistant varieties, full sun, adequate spacing, remove heavily infected leaves. **B:** *Ampelomyces quisqualis* hyperparasite; *Bacillus* spp. **I:** potassium bicarbonate, sulfur, horticultural oil, potassium silicate (Si); rotate modes of action. **X:** not usually fatal; if fruit is affected, harvest early. **S:** [UC IPM cucurbit powdery mildew](https://ipm.ucanr.edu/agriculture/cucurbits/powdery-mildew/), [Si review](https://doi.org/10.1093/jxb/ers329).

**4.4.2 Downy mildew — *Pseudoperonospora cubensis***
**O:** **angular yellow lesions bounded by veins** on the upper surface; grey-purple sporulation on the underside in humid mornings. **C:** obligate oomycete; needs leaf wetness and high humidity; wind-dispersed; can defoliate in a week. **P:** (I, L) canopy density and N-driven leafiness raise humidity; no reliable mineral cure. **K:** airflow, drip irrigation, morning watering only, resistant varieties, remove infected leaves. **B:** limited. **I:** fixed copper (protectant), potassium bicarbonate (suppression), *B. subtilis*. **X:** rapid spread despite treatment → remove crop to protect later plantings. **S:** [UC IPM cucurbit downy mildew](https://ipm.ucanr.edu/agriculture/cucurbits/downy-mildew/).

**4.4.3 Cucumber beetles — *Diabrotica* / *Acalymma* spp.**
**O:** shot-holes and feeding scars; larvae damage roots; **the real problem is bacterial wilt transmission** — wilting vines with no root rot. **C:** overwinter in debris, emerge in spring, feed and transmit *Erwinia tracheiphila*. **P:** (I, L) no mineral link; stressed plants wilt faster. **K:** row covers until flowering, delayed planting, trap crops, remove wilted vines, clean debris. **B:** *Steinernema* nematodes against larvae; generalist predators. **I:** kaolin clay, neem, pyrethrin (check certifier). **X:** >5 % vines wilting → remove them; the disease is not recoverable. **S:** [UC IPM cucumber beetles](https://ipm.ucanr.edu/agriculture/cucurbits/cucumber-beetles/).

### 4.5 Apple

**4.5.1 Apple scab — *Venturia inaequalis***
**O:** olive-green to black velvety spots on leaves and fruit; leaves may drop; fruit cracks and becomes scabby. **C:** ascospores from overwintered leaf litter; infection requires **leaf wetness** in spring; several cycles per season. **P:** (I, L) N-driven succulent growth is more susceptible; K and Ca affect fruit skin quality but not scab directly. **K:** rake/remove leaf litter, prune for airflow, choose scab-resistant cultivars, avoid overhead irrigation. **B:** *B. subtilis*, *Trichoderma*. **I:** sulfur, lime sulfur (dormant), fixed copper (dormant); captan is **not** organic. **X:** if fruit is >30 % scabby, the crop is not marketable — plan the orchard sanitation for next year. **S:** [UC IPM apple scab](https://ipm.ucanr.edu/agriculture/apple/apple-scab/).

**4.5.2 Fire blight — *Erwinia amylovora***
**O:** sudden blackening of shoot tips forming a **"shepherd's crook"**; milky ooze from cankers in humid weather; fruit turns black and mummifies. **C:** bacteria multiply in blossom nectar, spread by insects and rain splash; warm (>18 °C) wet bloom periods. **P:** (I, M) **excess N and succulent growth increase susceptibility** — this is one of the better-established nutrition links in tree fruit. **K:** prune 30 cm below symptoms when dry, sterilise tools, remove cankers in winter, avoid heavy N, choose resistant rootstocks. **B:** *Bacillus* and *Pseudomonas* antagonists are used in bloom sprays. **I:** copper (dormant), lime sulfur; streptomycin is **not** organic and is restricted in many jurisdictions. **X:** strikes on the central leader or trunk → call an arborist/extension; the tree may need removal. **S:** [UC IPM apple fire blight](https://ipm.ucanr.edu/agriculture/apple/fire-blight/).

**4.5.3 Powdery mildew — *Podosphaera leucotricha***
**O:** white felt-like patches on shoot tips and leaves, leaf curling, silvered scarring on fruit. **C:** overwinters in buds; spreads in mild weather without free water. **P:** (I, L) excess N and shade; no strong mineral lever. **K:** remove infected shoot tips at pruning, open the canopy. **I:** sulfur (careful: some apple varieties are sulfur-sensitive), potassium bicarbonate, oils. **S:** [UC IPM apple powdery mildew](https://ipm.ucanr.edu/agriculture/apple/powdery-mildew/).

**4.5.4 Codling moth — *Cydia pomonella***
**O:** small circular entry hole with **reddish-brown frass** at the calyx or side of fruit; larvae tunnel to the core. **C:** 1–3 generations; larvae overwinter in bark and litter; adults fly at dusk in warm weather. **P:** (I, L) none nutritional. **K:** pheromone trapping and degree-day timing, trunk banding, remove infested fruit weekly, chicken/duck predation in orchards. **B:** *Trichogramma*, granulosis virus (CpGV), entomopathogenic nematodes. **I:** kaolin clay, CpGV (organic-compatible), pheromone mating disruption. **X:** >2 % fruit damage at harvest → plan mating disruption for next season. **S:** [UC IPM codling moth](https://ipm.ucanr.edu/agriculture/apple/codling-moth/).

### 4.6 Grape

**4.6.1 Powdery mildew — *Erysiphe necator***
**O:** ash-grey powdery coating on leaves and fruit; berries crack and rot; "flag shoots" in spring. **C:** no free water needed; shaded, humid canopies; overwinters in buds and as cleistothecia on bark. **P:** (I, M) excess N and dense canopies increase severity; Si is not a major lever in grape. **K:** shoot thinning, leaf removal around fruit, canopy division, remove flag shoots. **B:** *Ampelomyces quisqualis*. **I:** sulfur (the backbone of organic grape PM control), potassium bicarbonate, oils; watch sulfur phytotoxicity above ~30 °C. **S:** [UC IPM grape powdery mildew](https://ipm.ucanr.edu/agriculture/grape/powdery-mildew/).

**4.6.2 Downy mildew — *Plasmopara viticola***
**O:** yellow **"oil spots"** on upper leaf surfaces; white downy growth on the underside in humid conditions; berries turn brown and shrivel. **C:** needs rain and leaf wetness; overwinters as oospores in litter. **P:** (I, L) canopy humidity; no reliable mineral cure. **K:** open canopy, leaf removal, avoid dense rows, destroy litter. **I:** fixed copper (the mainstay — mind soil accumulation), potassium bicarbonate, *B. subtilis*. **X:** repeated oil spots through veraison → consult; organic copper programmes may be insufficient in wet years. **S:** [UC IPM grape downy mildew](https://ipm.ucanr.edu/agriculture/grape/downy-mildew/).

**4.6.3 Botrytis bunch rot — *Botrytis cinerea***
**O:** soft brown rot with grey fuzzy mould on berries; often starts at wounds, split berries or the bunch interior. **C:** ubiquitous; needs free moisture and wounded or tight-clustered fruit; cool wet pre-harvest. **P:** (I, M) **excess N and dense canopies** create the microclimate; Ca nutrition affects berry skin strength. **K:** leaf removal, cluster thinning, control insects that wound berries, harvest promptly. **B:** *Trichoderma*, *Aureobasidium pullulans* (used commercially). **I:** potassium bicarbonate, *B. subtilis*, oils. **S:** [UC IPM grape Botrytis bunch rot](https://ipm.ucanr.edu/agriculture/grape/botrytis-bunch-rot/).

### 4.7 Citrus

**4.7.1 Huanglongbing (HLB) / Asian citrus psyllid**
**O:** **blotchy, asymmetric mottle** (not interveinal), yellow shoots, lopsided small fruit with bitter juice, twig dieback. **C:** *Candidatus* Liberibacter vectored by *Diaphorina citri*; psyllid nymphs feed on new flush. **P:** (I, L) nutrition does not cure HLB; balanced nutrition only reduces expression of deficiency-like symptoms. **K:** psyllid monitoring, remove infected trees where mandated, use clean nursery stock, coordinated area-wide management. **B:** *Tamarixia radiata* parasitoid. **I:** horticultural oils and soaps against nymphs; kaolin. **X:** confirmed HLB → report to the state agriculture authority; removal may be legally required. **S:** [UC IPM Asian citrus psyllid](https://ipm.ucanr.edu/agriculture/citrus/asian-citrus-psyllid/).

**4.7.2 Brown rot — *Phytophthora* spp.**
**O:** water-soaked brown rot of fruit, often at the stem end; white mould in humid conditions; fruit drops. **C:** splashing water, soil contact, high water tables. **P:** (I, M) **excess irrigation and poor drainage** are the drivers. **K:** skirt-prune, keep fruit off the ground, improve drainage, manage irrigation. **I:** fixed copper (careful — copper accumulates in citrus soils). **S:** [UC IPM citrus brown rot](https://ipm.ucanr.edu/agriculture/citrus/brown-rot/).

**4.7.3 Citrus red mite — *Panonychus citri***
**O:** pale stippling and grey/silvery leaves, leaf drop, small fruit; mites on upper leaf surfaces. **C:** hot dry weather; multiple generations; dust and stress favour outbreaks. **P:** (I, L) **water stress and dust** increase susceptibility; K-stressed trees appear more sensitive. **K:** reduce dust, maintain irrigation, avoid broad-spectrum sprays that kill predators. **B:** predatory mites (*Phytoseiulus*, *Neoseiulus*), *Stethorus* beetles. **I:** horticultural oil (the backbone), insecticidal soap. **S:** [UC IPM citrus red mite](https://ipm.ucanr.edu/agriculture/citrus/citrus-red-mite/).

### 4.8 Strawberry

**4.8.1 Grey mould — *Botrytis cinerea***
**O:** soft brown fruit rot with grey sporulation; flowers blighted in wet weather. **C:** wet flowers, dense canopy, wounded fruit; ubiquitous inoculum. **P:** (I, M) excess N and dense foliage; Ca and B affect fruit firmness and skin integrity. **K:** raised beds, straw mulch, drip irrigation, remove dead leaves and infected fruit, avoid overhead water. **B:** *Trichoderma*, *Aureobasidium*, *Bacillus*. **I:** potassium bicarbonate, *B. subtilis*, oils. **S:** [UC IPM strawberry Botrytis](https://ipm.ucanr.edu/agriculture/strawberry/botrytis-fruit-rot/).

**4.8.2 Anthracnose — *Colletotrichum* spp.**
**O:** sunken dark lesions on fruit with **black acervuli** (pinhead specks); stolon and crown lesions; plant collapse. **C:** warm wet weather, splash dispersal, infected transplants. **P:** (I, L) no strong mineral link. **K:** certified plants, rotation, remove infected plants, avoid overhead irrigation. **I:** copper (limited efficacy). **X:** crown rot with wilting → remove plants and the surrounding plug. **S:** [UC IPM strawberry anthracnose](https://ipm.ucanr.edu/agriculture/strawberry/anthracnose/).

**4.8.3 Powdery mildew — *Podosphaera aphanis***
**O:** white patches on the **underside** of leaves, upward curling of leaf margins, purple blotching; fruit may be covered. **C:** mild temperatures, high humidity, no free water needed. **P:** (I, L) excess N. **K:** open canopy, remove old leaves. **I:** sulfur (avoid in high heat), potassium bicarbonate, oils. **S:** [UC IPM strawberry powdery mildew](https://ipm.ucanr.edu/agriculture/strawberry/powdery-mildew/).

**4.8.4 Two-spotted spider mite — *Tetranychus urticae***
**O:** fine pale stippling, bronzing, fine webbing on leaf undersides; mites visible with a hand lens. **C:** hot dry weather, dusty conditions, 7–10 day generations. **P:** (I, M) **water stress and low K** are associated with worse outbreaks; drought-stressed plants are more susceptible. **K:** keep water up, reduce dust, avoid broad-spectrum insecticides, monitor undersides. **B:** *Phytoseiulus persimilis*, *Neoseiulus californicus*, predatory midges. **I:** horticultural oil, insecticidal soap (contact only — coverage matters). **S:** [UC IPM Pest Note: spider mites](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7405.html).

### 4.9 Lettuce

**4.9.1 Downy mildew — *Bremia lactucae***
**O:** pale yellow **angular lesions bounded by veins** on upper leaves; white sporulation on the underside; head rot in severe cases. **C:** cool wet weather, leaf wetness, wind-dispersed sporangia; seed-borne. **P:** (I, L) dense canopy and overhead irrigation; Ca-related tipburn often co-occurs but is a separate problem. **K:** resistant varieties (many races — rotate resistance genes), drip irrigation, spacing, morning watering. **I:** copper (limited), potassium bicarbonate. **S:** [UC IPM lettuce downy mildew](https://ipm.ucanr.edu/agriculture/lettuce/downy-mildew/).

**4.9.2 Tipburn** *(physiological — Ca delivery, not a pathogen)*
**O:** brown necrotic margins on the **inner, youngest** head leaves; often invisible until the head is cut. **C:** rapid growth, high humidity/low transpiration, irregular irrigation, high N. **P:** (I, S for mechanism / M for practice) Ca is immobile and delivery fails when transpiration is low; soil Ca is usually adequate. **K:** choose tipburn-tolerant varieties, steady irrigation, avoid excessive N, increase airflow, harvest timely. **I:** foliar Ca is weakly effective; the lever is water and growth rate. **S:** [UC IPM lettuce tipburn](https://ipm.ucanr.edu/agriculture/lettuce/tipburn/).

### 4.10 Maize

**4.10.1 Gray leaf spot — *Cercospora zeae-maydis***
**O:** long **rectangular grey-tan lesions running parallel to veins**, later coalescing. **C:** survives on residue; needs high humidity and prolonged leaf wetness; no-till and continuous maize increase it. **P:** (I, M) K deficiency and low soil K increase severity in some trials; excess N with low K worsens it. **K:** rotation, residue management, resistant hybrids, wider rows for airflow. **I:** no effective organic input; rely on genetics and rotation. **S:** [Crop Protection Network](https://cropprotectionnetwork.org/encyclopedia/gray-leaf-spot-of-corn).

**4.10.2 Common rust — *Puccinia sorghi***
**O:** cinnamon-brown pustules on **both** leaf surfaces, rupturing the epidermis. **C:** wind-borne urediniospores from southern sources; cool (16–23 °C) moist weather. **P:** (I, L) excess N and late planting can increase severity. **K:** resistant hybrids, early planting. **I:** sulfur is not practical at field scale; rely on resistance. **S:** [CPN common rust of corn](https://cropprotectionnetwork.org/encyclopedia/common-rust-of-corn).

**4.10.3 Northern corn leaf blight — *Exserohilum turcicum***
**O:** long **cigar-shaped grey-green to tan lesions** 3–15 cm, starting on lower leaves. **C:** residue-borne; moderate temperatures and long dew periods. **P:** (I, L) low K and unbalanced N are associated with greater severity. **K:** rotation, residue burial, resistant hybrids. **S:** [CPN northern corn leaf blight](https://cropprotectionnetwork.org/encyclopedia/northern-corn-leaf-blight-of-corn).

**4.10.4 Tar spot — *Phyllachora maydis***
**O:** small black, raised, tar-like stromata on both leaf surfaces; heavy infection causes rapid blighting. **C:** cool, humid, prolonged wetness; residue-borne; recently invasive in North America. **P:** (I, A) nutritional predisposition is not established. **K:** rotation, residue management, resistant hybrids, harvest hygiene. **X:** new regional detection → report to extension; it is a regulated-surveillance disease in some areas. **S:** [CPN tar spot](https://cropprotectionnetwork.org/encyclopedia/tar-spot-of-corn).

### 4.11 Wheat

**4.11.1 Fusarium head blight (scab) — *Fusarium graminearum***
**O:** bleached spikelets (often part of the head) with **pink-orange sporulation** at the glume base; shrivelled grey kernels; **DON mycotoxin** risk. **C:** infection at flowering, wet humid weather, maize residue as inoculum. **P:** (I, L) excess N and dense stands increase humidity; Ca and micronutrients do not prevent infection. **K:** rotate away from maize, bury residue, choose moderately resistant varieties, time planting to avoid flowering in wet periods, separate and test grain. **I:** no reliable organic fungicide; the levers are rotation, variety and harvest hygiene. **X:** grain with visible scab → test for DON before any use, including feed. **S:** [CPN fusarium head blight of wheat](https://cropprotectionnetwork.org/encyclopedia/fusarium-head-blight-of-wheat).

**4.11.2 Stripe rust — *Puccinia striiformis* f. sp. *tritici***
**O:** bright yellow-orange pustules arranged in **stripes between veins**; severe cases kill the flag leaf. **C:** cool (10–18 °C) moist weather; wind-borne; new races defeat resistance regularly. **P:** (I, L) excess N lengthens the susceptible period. **K:** resistant varieties (race-specific — check current virulence), early planting, avoid excess N. **S:** [Wyoming Extension stripe rust](https://wyoextension.org/agpubs/pubs/B-1345-stripe-rust_web.pdf).

### 4.12 Rice

**4.12.1 Rice blast — *Magnaporthe oryzae***
**O:** **diamond/spindle-shaped lesions with grey centres and brown margins**; neck blast causes lodging and white heads. **C:** high humidity, long dew, high N, susceptible varieties; airborne conidia. **P:** (I, S for N link) **excess N is one of the best-documented nutritional predisposers to blast**; Si reduces blast severity. **K:** balanced N (split applications), Si amendment, resistant varieties, water management, avoid dense sowing. **B:** *Bacillus* and *Pseudomonas* strains show suppression in trials. **I:** silicon (slag or silicate) is the main permitted input with real support. **S:** [LSU AgCenter rice diseases](https://www.lsuagcenter.com/topics/crops/rice/diseases).

**4.12.2 Sheath blight — *Rhizoctonia solani***
**O:** oval greenish-grey lesions on leaf sheaths near the water line, banded, spreading upward; lodging. **C:** high humidity, dense canopy, high N, sclerotia in soil and floating on water. **P:** (I, M) excess N increases severity. **K:** reduce plant density, balanced N, water management, rotation. **I:** limited organic options. **S:** [LSU AgCenter rice diseases](https://www.lsuagcenter.com/topics/crops/rice/diseases).

### 4.13 Soybean

**4.13.1 Frogeye leaf spot — *Cercospora sojina***
**O:** circular to angular spots with **light grey centres and reddish-brown margins**. **C:** warm humid weather, residue-borne, seed-borne; resistance-breaking races exist. **P:** (I, L) K sufficiency is associated with lower severity. **K:** resistant varieties, rotation, clean seed. **S:** [CPN frogeye leaf spot](https://cropprotectionnetwork.org/encyclopedia/frogeye-leaf-spot-of-soybean).

**4.13.2 Sudden death syndrome — *Fusarium virguliforme***
**O:** **interveinal chlorosis and necrosis** with green veins, starting at flowering; root rot; leaves may drop but petioles stay. **C:** cool wet soils at planting, compaction, soybean cyst nematode co-infection. **P:** (I, M) soil compaction and poor drainage are the strongest field predictors; K deficiency can mimic the leaf pattern. **K:** resistant varieties, rotation with maize, reduce compaction, manage SCN, avoid early planting into cold wet soil. **I:** seed treatments are not organic-effective; the levers are soil structure and genetics. **S:** [CPN sudden death syndrome](https://cropprotectionnetwork.org/encyclopedia/sudden-death-syndrome-of-soybean).

### 4.14 Cassava

**4.14.1 Cassava mosaic disease (CMD)**
**O:** pale yellow to near-white **mosaic patches** mixed with green, often near the leaf base; leaves distorted, reduced in size; stunting. **C:** begomoviruses transmitted by **whitefly (*Bemisia tabaci*)** and through infected cuttings. **P:** (I, L) plant vigour and N status affect symptom expression, not infection. **K:** **clean planting material is the single effective control**, roguing, resistant varieties, whitefly management, avoid moving cuttings between regions. **I:** oils/soaps against whitefly; no cure for the virus. **X:** severely mosaic plants → uproot and replace with clean stock. **S:** [IITA/CGIAR, Pests and Diseases of Cassava](https://cgspace.cgiar.org/bitstreams/e4f234f2-ad73-4579-9485-7e93c2d1b8fc/download).

**4.14.2 Cassava brown streak disease (CBSD)**
**O:** yellow blotches on leaves (often subtle) **plus the diagnostic root necrosis** — brown corky rot in the starchy root, making it inedible; stem lesions. **C:** whitefly-vectored and cutting-borne; symptoms in roots appear long after leaf symptoms. **P:** (I, L) none established. **K:** clean seed systems, resistant varieties, roguing, regional movement restrictions. **X:** root necrosis confirmed → destroy the crop, do not sell or plant the cuttings. **S:** [IITA/CGIAR](https://cgspace.cgiar.org/bitstreams/e4f234f2-ad73-4579-9485-7e93c2d1b8fc/download).

**4.14.3 Cassava green mite — *Mononychellus tanajoa***
**O:** leaf chlorosis, downward curling and deformation especially at the terminal shoot, stunting; mites ~0.8 mm, needing a lens. **C:** hot dry weather; wind dispersal; multiple generations. **P:** (I, L) drought stress worsens impact. **K:** resistant/tolerant varieties, conserve predators, avoid dusty conditions. **B:** *Typhlodromalus aripo* and other phytoseiids are the classical control. **I:** horticultural oil/soap. **S:** [IITA/CGIAR](https://cgspace.cgiar.org/bitstreams/e4f234f2-ad73-4579-9485-7e93c2d1b8fc/download).

**4.14.4 Cassava bacterial blight — *Xanthomonas axonopodis* pv. *manihotis***
**O:** angular water-soaked leaf spots, blight, wilting, **exudate droplets** on stems, dieback. **C:** rain splash, contaminated tools and cuttings; warm wet season. **P:** (I, L) none established. **K:** clean cuttings, crop rotation, remove infected plants, disinfect tools. **S:** [IITA/CGIAR](https://cgspace.cgiar.org/bitstreams/e4f234f2-ad73-4579-9485-7e93c2d1b8fc/download).

### 4.15 Brassicas

**4.15.1 Black rot — *Xanthomonas campestris* pv. *campestris***
**O:** V-shaped yellow lesions at leaf margins with blackened veins; leaves drop; heads rot. **C:** seed-borne and debris-borne, splash-dispersed, warm wet weather. **P:** (I, L) B and Ca nutrition affect tissue integrity but do not prevent infection. **K:** hot-water seed treatment, certified seed, rotation ≥3 years, avoid overhead irrigation, remove debris and volunteer brassicas. **I:** copper is only weakly effective and resistance is widespread. **X:** >20 % plants with vein blackening → harvest early or destroy. **S:** [Connecticut Agricultural Experiment Station](https://portal.ct.gov/-/media/caes/fact-sheets/black-rot-of-brassicas.pdf).

**4.15.2 Clubroot — *Plasmodiophora brassicae***
**O:** wilting in hot weather, yellowing, stunted plants; **swollen, distorted roots**; plants pull up easily. **C:** obligate parasite; survives 10+ years as resting spores; favoured by **acid soil (pH < 6.5), wet soil and brassica volunteers**. **P:** (I, S) **pH and Ca are the strongest environmental levers** — liming to pH ~7 reduces severity; B nutrition is secondary. **K:** long rotation (≥4 years, ideally 7), raise pH with lime, improve drainage, control brassica weeds, clean equipment and boots, resistant varieties. **B:** *Trichoderma* and *Bacillus* show some suppression; not a cure. **I:** lime (the main tool), boron where tested deficient; **do not apply lime to potatoes in the same rotation**. **X:** clubroot confirmed on a field → quarantine that field's brassica production and sanitise machinery. **S:** [UMD Extension clubroot](https://www.extension.umd.edu/resource/club-root-found-brassica-crops), [UConn IPM](https://ipm.cahnr.uconn.edu/black-rot-on-cole-crop-transplants/).

### 4.16 Cross-crop sucking pests

**4.16.1 Aphids**
**O:** colonies on young shoots and leaf undersides, **honeydew and sooty mould**, curled/distorted new growth, cast skins; winged forms when crowding. **C:** parthenogenetic, explosive in cool-mild weather; wind-dispersed; many species are virus vectors. **P:** (I, M) **excess N raises phloem amino acid content and increases fecundity** — the best-supported nutrition-pest link; excess N also produces soft tissue. **K:** monitor early, encourage natural enemies (parasitoid wasps, hoverflies, ladybirds), avoid broad-spectrum sprays, remove heavily infested tips, reflective mulch. **B:** *Aphidius*, *Lysiphlebus*, *Chrysoperla*, entomopathogenic fungi. **I:** insecticidal soap, horticultural oil, neem (see §5.5 for pollinator caveats). **S:** [UC IPM Pest Note: aphids](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7401.html).

**4.16.2 Thrips**
**O:** **silvery stippling/scarring**, black faecal flecks, distorted flowers and fruit, "ghost" patches; thrips need a lens. **C:** dry warm weather; hide in flowers and leaf axils; vectors of tospoviruses (TSWV, INSV). **P:** (I, L) excess N and lush flowers can concentrate them; drought stress worsens damage. **K:** blue sticky traps, weed host removal, screen houses, avoid moving infested plants. **B:** *Orius* bugs, predatory mites, entomopathogenic fungi. **I:** spinosad (check certifier), neem, oils — coverage into flowers is the limiting factor. **S:** [UC IPM Pest Note: thrips](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7429.html).

**4.16.3 Whiteflies**
**O:** tiny white adults that fly up when disturbed, nymphs and eggs on leaf undersides, honeydew, sooty mould, yellowing; virus vectors. **C:** warm weather, greenhouse and tunnel populations build fast; broad host range. **P:** (I, L) excess N supports larger populations. **K:** exclusion mesh, yellow sticky traps, remove crop debris promptly, avoid overlaps of susceptible crops. **B:** *Encarsia formosa*, *Eretmocerus*, *Beauveria*. **I:** insecticidal soap, horticultural oil — target nymphs, repeat at 5–7 days. **S:** [UC IPM Pest Note: whiteflies](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7409.html).

**4.16.4 Spider mites (cross-crop)**
**O:** stippling, bronzing, fine webbing; mites on undersides; hot spots at field edges and dusty rows. **C:** hot dry weather, dust, broad-spectrum sprays that kill predators. **P:** (I, M) **water stress and low K** are the consistent correlates; drought-stressed plants are more damaged. **K:** irrigation, dust suppression, predator conservation, monitor undersides weekly. **B:** *Phytoseiulus persimilis*, *Neoseiulus californicus*, *Feltiella*. **I:** horticultural oil, soap (contact only). **S:** [UC IPM Pest Note: spider mites](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7405.html).
---

## 5. Myth and safety check

The purpose of this section is not to win arguments. It is to stop the diagnostic engine from repeating claims that will cost a grower a crop, and to give a defensible answer when a user asserts them.

### 5.1 "Brix refractometer reading predicts pest and disease resistance"

**The claim.** Sap Brix above ~12 (ideally 14) means the plant is healthy and insects will not attack it; below 12 means poor health and pest pressure.

**What is supported.** A refractometer does measure dissolved solids (mostly sugars) in expressed sap, and Brix is a legitimate, useful measure of fruit maturity and quality. Plant condition does affect herbivores.

**What is not supported.** Washington State University's extension analysis is blunt: the claim that high leaf-sap Brix protects crops from insects "offers appealing certainty, but little research or basic insect biology supports it" ([CSANR, WSU](https://csanr.wsu.edu/unraveling-the-brix-insect-story/)). Two assumptions fail. First, "insects do not attack healthy plants" is only half true: the plant-stress hypothesis and the plant-vigour hypothesis predict *opposite* preferences for different feeding guilds, and reviews summarised in that analysis found both patterns depending on insect type. Second, there is no mechanism by which a bulk soluble-solids reading could be sensed by an insect or would be limiting across guilds. The conclusion is precise: "if insects that feed differently respond to plant stress in opposite directions, then no single number can predict insect response."

**Engine handling.** Grade **A**. If a user reports a Brix reading, acknowledge it as a plant-condition observation, do not convert it into a pest-risk score, and offer the actual discriminators (crop stage, canopy density, N status, monitoring counts).

### 5.2 "Albrecht base-saturation ratios are the key to soil and plant health"

**The claim.** Soils should sit at roughly 60–75 % Ca, 10–20 % Mg, 2–5 % K base saturation; deviations cause disease and poor quality, and correcting the ratios fixes them.

**What is supported.** Calcium matters for soil structure and root growth. Base saturation is a real, measurable property. Extreme values are informative — very high sodium or very low calcium saturation is a genuine warning sign.

**What is not supported.** British Columbia's soil science factsheet states that worldwide research "has not found consistent evidence to support nutrient ratios as the main guide for fertilizer decisions", that crops grow well across a wide range of ratios as long as pH is suitable and nutrients are not deficient, that there is no consistent evidence fixed ratios improve soil health, and that chasing ratios can lead to "costly, impractical, or even harmful nutrient application rates" ([BC Ministry of Agriculture](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/nutrient_ratios.pdf)). A literature review prepared for the Organic Research Centre reaches the same conclusion, citing Kopittke and Menzies (2007) that available data do not support BCSR claims and that soil chemical, physical and biological fertility cannot be linked to nutrient ratios, plus trials (Schonbeck 2000; Kelling et al. 1996) in which changing Ca:Mg ratios had no effect on soil organic matter, biological activity, weeds, disease or earthworm numbers ([ORC review](https://www.organicresearchcentre.com/wp-content/uploads/2022/01/Base-Cation-Saturation-Ratio-BCSR-based-on-the-work-of-W.A.-Albrecht_literature-review.pdf)).

**The defensible position.** Test nutrient *sufficiency* (the SLAN approach), fix pH and physical constraints, and treat ratios as descriptive flags. A ratio can make adequate nutrients look "wrong" — that is the specific failure mode to warn about.

**Engine handling.** Grade **A** for the prescription; **M** for "extreme base saturation is worth investigating".

### 5.3 "Epsom salt is a universal cure"

**The claim.** A tablespoon of Epsom salt per plant (or in the planting hole) prevents blossom-end rot, greens up yellow leaves, and boosts flowering.

**What is supported.** Magnesium sulfate is a genuine Mg and S source. Where a soil or tissue test documents Mg deficiency, it is a legitimate correction — and in US organic production it is allowed *only* "with a documented soil deficiency" ([7 CFR 205.601(j)(6)](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-I/subchapter-M/part-205/subpart-I/section-205.601)).

**What is not supported.** That it is harmless or universally beneficial. The University of Saskatchewan's extension article states plainly that Epsom salts are "bad for your soil and are not recommended unless you have a soil test that says you are deficient in magnesium", that Mg deficiency is uncommon in many soils, and that many plants already suffer from excess salts ([University of Saskatchewan](https://gardening.usask.ca/articles-and-lists/articles-healthysoils/epsom-salts-are-not-recommended-for-tomatos.php)). It also cannot fix blossom-end rot, which is a calcium-delivery problem driven by water relations ([Ohio State](https://www11.maine.gov/dacf/php/gotpests/diseases/factsheets/blos-end-rot-ohio.pdf)).

**Engine handling.** Grade **A** as a universal cure; **M** as a tested-deficiency correction. Contraindication: adding sulfate salts to an already saline soil or a closed potting mix.

### 5.4 "Baking soda spray cures fungal disease"

**The claim.** Sodium bicarbonate sprayed at ~1 tablespoon per litre controls powdery mildew, black spot and blights.

**What is supported.** Bicarbonate salts have contact fungistatic activity against some surface fungi, and **potassium** bicarbonate is a registered, organic-allowed disease-control substance in the US ([7 CFR 205.601(i)(9)](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-I/subchapter-M/part-205/subpart-I/section-205.601)). It works as a protectant requiring good coverage and repeat application, and it has no systemic or curative action.

**What is not supported.** That sodium bicarbonate is equivalent, safe, or legal as a crop protectant. It does **not** appear among the substances allowed for crop disease control in 205.601(i) (the list includes potassium bicarbonate, elemental sulfur, fixed coppers, horticultural oils, lime sulfur and potassium silicate). Sodium accumulates in soil and in potting media, with the same structural and phytotoxic consequences as any salt load. Efficacy claims for "cures" are not supported by the label-style evidence base; `unverified` for specific dose-response comparisons.

**Engine handling.** Grade **L** for suppression of powdery mildew on contact; **A** for "cure". Recommend potassium bicarbonate where a bicarbonate is wanted, and note the organic-status difference.

### 5.5 "Compost tea cures disease"

**The claim.** Aerated compost tea, sprayed weekly, suppresses or cures foliar disease and replaces fungicides.

**What is supported.** Compost teas can suppress some diseases in some trials, and the effect has been demonstrated under controlled conditions — for example, suppression of *Pythium* damping-off in container media, where efficacy depended on compost type and brewing method ([Phytopathology 2004](https://doi.org/10.1094/PHYTO.2004.94.11.1156)). Compost itself, as a soil amendment, has better and broader support for soil function than tea has for foliar disease.

**What is not supported.** Consistent, predictable field disease control. Efficacy varies with feedstock, brewing, microbial community, crop, pathogen and timing, which is why the primary literature reports both suppression and failure. There is also a food-safety dimension: manure-based teas applied to edible parts are a contamination risk if the feedstock was not properly composted.

**Engine handling.** Grade **L** for disease suppression, **A** for "cure". Frame as "a suppressive practice with inconsistent results, not a replacement for sanitation and resistant varieties".

### 5.6 "Neem is natural, so it is safe for pollinators and beneficials"

**The claim.** Neem oil/azadirachtin is organic and harmless to bees, ladybirds and parasitoids.

**What is supported.** Azadirachtin has low acute toxicity to adult honeybees relative to many insecticides, and it is a legitimate low-risk option with repellent, antifeedant and growth-disrupting action. It degrades relatively quickly in sunlight.

**What is not supported.** That it is harmless. Azadirachtin is a growth disruptor, and studies document toxicological hazard to bee brood and to non-*Apis* pollinators — for example, a 2018 study found the "reduced-risk" insecticide azadirachtin poses a toxicological hazard to stingless bee (*Partamona helleri*) queens ([Chemosphere 2018](https://doi.org/10.1016/j.chemosphere.2018.03.030)). Neem is also broad-spectrum against soft-bodied beneficials (lacewing larvae, predatory mites, some parasitoids) when they are hit by spray.

**Practical rule.** Spray in the evening when pollinators are not flying, never on open bloom, never on a crop that is being pollinated that week, and observe the label's bee caution. "Organic" describes the certification, not the ecology.

### 5.7 Adjacent claims worth encoding

| Claim | Verdict | One-line reason |
|---|---|---|
| "Copper is organic so it is safe" | **Not supported** | 205.601 requires copper be used to *minimise accumulation in soil*; it is persistent, toxic to earthworms and aquatic life, and selects copper-resistant bacteria. |
| "Wood ash is a free fertiliser" | **Partly** | It supplies K and raises pH — useful on acid soils, harmful on alkaline ones, and heavy-metal/PAH content varies with the source. |
| "Companion planting controls pests" | **A/L** | Some trap-cropping and repellent effects are real at field scale; most garden-centre pairing claims are untested. |
| "Hardening off / silica sprays make leaves too tough to eat" | **L** | Si does reduce feeding by some insects in some crops; generalising to all pests is unsupported. |
| "You can see nutrient deficiency in a photo" | **Partly** | You can see a *pattern consistent with* a deficiency; you cannot see the cause (see §6). |

---

## 6. Confidence rules for the diagnostic engine

### 6.1 The three evidence tiers

| Tier | Available evidence | What the engine may conclude | What it must not conclude |
|---|---|---|---|
| **A — image only** | One or more photos, no measurements | Organ affected; lesion geometry; symmetry; within-plant and within-field distribution; presence of signs (sporulation, frass, webbing, honeydew) if visible at the resolution provided | That a specific nutrient is deficient; that a specific pathogen is present; that a treatment will work |
| **B — image + hand lens / field test** | 10–20× lens, rub test, water test, cut test, EC/pH meter | Mites, thrips, aphid mummies, rust pustules vs oedema, sporulation type (downy vs powdery), root symptoms, soil EC/pH | Pathogen species; virus identity; nutrient concentration |
| **C — image + laboratory** | Soil test, tissue test, pathogen isolation/sequencing, ELISA/PCR, herbicide residue assay | Confirmed diagnosis; deficiency/toxic concentration; virus identity; residue source | (nothing — this is the confirmatory tier) |

### 6.2 What a photo alone can and cannot do

**Can do (Tier A):**
- Fix the **organ and age of tissue** — this alone eliminates roughly half the differential (old leaves → mobile nutrients; young leaves → immobile nutrients and Ca/B).
- Measure **symmetry**: bilateral symmetry across the midrib and repetition across many leaves at the same node points to a physiological cause; patchiness points to a biological or chemical one.
- Detect **signs**: white powder (powdery mildew), downy growth on undersides (downy mildew), rust pustules, black acervuli, frass, webbing, honeydew/sooty mould, mosaic.
- Detect **pattern at field scale** if the user supplies it: an edge gradient (drift), a low spot (waterlogging), a spread front (pathogen), a whole-block uniformity (nutrition or salinity).
- Recognise **distortion without chlorosis** — a strong pointer to Ca/B/Cu or herbicide.

**Cannot do:**
- Distinguish K deficiency from salinity burn, or Mg deficiency from early virus mosaic, or Fe from Mn, or Zn distortion from herbicide, from a single leaf.
- See the leaf underside, the roots, or the timeline.
- Quantify anything. Colour is a rendering, not a measurement.

### 6.3 Uncertainty language (use exactly these forms)

| Situation | Say | Do not say |
|---|---|---|
| One hypothesis clearly ahead on Tier A evidence | "Most consistent with X; Y cannot be excluded." | "This is X." |
| Two or three plausible candidates | "Differential: X, Y, Z. The cheapest discriminator is [test]." | A single diagnosis |
| Tier A only, nutrient suspected | "Pattern is consistent with a mobile-nutrient deficiency; a soil or tissue test is required to confirm." | "Your soil is deficient in N." |
| Signs visible but species ambiguous | "A powdery mildew; species identification needs a lens/lab." | "*Podosphaera xanthii*" |
| User asserts a myth | "That claim is not supported by the evidence; here is what is." | Silence, or agreement to be agreeable |
| Risk of harm from a wrong action | "Do not apply B/Cu/Mo without a test." | A rate |

**Numeric confidence.** If the engine must output a number, output a **ranked differential with an explicit evidence tier**, not a bare percentage. A percentage implies a calibrated posterior that a single photograph cannot supply. If a number is required for UI reasons, cap Tier-A confidence at "moderate" and attach the missing-test flag.

### 6.4 Discriminator table (the engine's core lookup)

| Confusion | Cheapest discriminator | Decision rule |
|---|---|---|
| K deficiency vs salinity | Soil/water EC | EC high → salinity; EC normal + low exchangeable K → K |
| Mg deficiency vs Fe deficiency | Leaf age | Old leaves → Mg; young leaves → Fe |
| Fe vs Mn deficiency | Necrotic flecks | Flecks present → Mn; clean interveinal chlorosis → Fe |
| Ca vs B | Terminal bud and fruit | Bud death/hollow stem → B; fruit end-rot/curled leaf tips with intact bud → Ca |
| Zn deficiency vs herbicide | Distribution | Uniform and whole-block → Zn; edge gradient/directional → herbicide |
| Oedema vs rust | Rub test | Spores rub off orange/brown → rust; corky, no spore release → oedema |
| Powdery vs downy mildew | Leaf surface and weather | Upper surface, no free water needed → powdery; underside, needs wet → downy |
| Nutrient deficiency vs virus | Symmetry and mottle | Symmetrical, no mottle → nutrient; asymmetric blotchy mottle, leaf distortion → virus |
| Nutrient deficiency vs root rot | Root inspection + drainage | Brown soft roots, wet soil → root rot; white roots → nutrition |
| Sunscald vs fruit rot | Lesion character | Papery, dry, sharp boundary, exposed side → sunscald; sunken, margin, sporulation → pathogen |
| Spider mite vs thrips | Lens, at 10× | Mites + webbing + eggs → mites; slender insects + black faecal flecks + silvering → thrips |
| N deficiency vs S deficiency | Leaf age | Old → N; young → S |

### 6.5 Hard rules (safety and liability)

1. **No boron, copper or molybdenum recommendation without a soil or tissue test.** These three have the worst harm-to-benefit ratio when guessed. Encode as a hard block, not a warning.
2. **No pesticide product recommendation without a jurisdiction check.** Registration, maximum residue limits and organic listings differ by country and, in federal systems, by state/province. Name the active ingredient and its organic status, and tell the user to verify the label locally.
3. **No "cure" language for any biological or botanical input.** Use "suppression", "protection", "risk reduction".
4. **No diagnosis of a notifiable/regulated pest without a lab.** Late blight, HLB, CBSD, tar spot, quarantine nematodes — the engine should route to the authority, not confirm.
5. **Always give the safe-anyway action** alongside the uncertain diagnosis: improve airflow, fix drainage, remove infected tissue, stop adding salt, take a test. These are correct under almost every hypothesis and buy time for confirmation.
6. **Record what would change the answer.** Every output should carry the single test that would most reduce uncertainty, so the next interaction is better than this one.

### 6.6 Minimum capture protocol (what to ask the user for)

For a useful Tier-A read: (1) one **whole-plant** photo showing where on the plant the symptoms are; (2) one **close-up of the upper** leaf surface; (3) one **close-up of the lower** surface of the same leaf; (4) one photo showing the **field pattern** (several plants, or the row); (5) something for **scale**; (6) the answers to four questions — crop and cultivar, growth stage, irrigation method and recent weather, and what was applied in the last 30 days. Without (3) and (4), downy mildews, mites and drift are systematically missed.

---

## Appendix A — Source register

All URLs retrieved during preparation. "Fetched" = HTTP 200 with topic-relevant content read; "EPMC" = peer-reviewed record verified via Europe PMC metadata/abstract (publisher full text not fetched).

| # | Source | Type | Verified |
|---|---|---|---|
| 1 | [U Arizona AZ1609, Diagnosing Nutrient Deficiencies Quick-Reference](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1609.pdf) | Extension (US) | Fetched |
| 2 | [Penn State Extension, Diagnosing Poor Plant Health](https://extension.psu.edu/diagnosing-poor-plant-health) | Extension (US) | Fetched |
| 3 | [Iowa State ICM, Potassium deficiency symptoms in corn and soybean](https://crops.extension.iastate.edu/encyclopedia/potassium-deficiency-symptoms-corn-and-soybean-what-can-we-do-about-them) | Extension (US) | Fetched |
| 4 | [Cornell, salt damage](http://hort.cornell.edu/gardening/soil/salts.pdf) | Extension (US) | Fetched |
| 5 | [Virginia Cooperative Extension, herbicide injury](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/40815cda-9f5b-44e7-af0d-91467f17c64c/content) | Extension (US) | Fetched |
| 6 | [Connecticut Agricultural Experiment Station, edema](https://portal.ct.gov/-/media/caes/documents/publications/fact_sheets/plant_pathology_and_ecology/edema.pdf) | State agency | Fetched |
| 7 | [SDSU Extension, leaf scorch and sunscald](https://extension.sdstate.edu/leaf-scorch-and-sunscald-garden) | Extension (US) | Fetched |
| 8 | [UMD Extension, sunscald of vegetables](https://www.extension.umd.edu/resource/sunscald-vegetables) | Extension (US) | Fetched |
| 9 | [BC Ministry of Agriculture, sulphur deficiencies](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/600-series/631004-1_sulphur_deficiencies_in_central_bc.pdf) | Government (CA) | Fetched |
| 10 | [BC Ministry of Agriculture, Nutrient Ratios](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/agricultural-land-and-environment/soil-nutrients/nutrient_ratios.pdf) | Government (CA) | Fetched |
| 11 | [RHS, waterlogging and flooding](https://www.rhs.org.uk/soil-composts-mulches/waterlogging-flooding) | Horticultural society (UK) | Fetched |
| 12 | [RHS, blossom end rot](https://www.rhs.org.uk/problems/blossom-end-rot) | Horticultural society (UK) | Fetched |
| 13 | [Ohio State HYG-3117, blossom-end rot](https://www11.maine.gov/dacf/php/gotpests/diseases/factsheets/blos-end-rot-ohio.pdf) | Extension (US, mirrored) | Fetched |
| 14 | [US eCFR 7 CFR 205.601](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-I/subchapter-M/part-205/subpart-I/section-205.601) | Regulation (US) | Fetched |
| 15 | [Frontiers in Plant Science 2022, Plant mineral nutrition and disease resistance](https://doi.org/10.3389/fpls.2022.883970) | Review | EPMC |
| 16 | [Fauteux et al. 2005, Silicon and plant disease resistance against pathogenic fungi](https://doi.org/10.1016/j.femsle.2005.06.034) | Review | EPMC |
| 17 | [Van Bockhaven et al. 2013, Silicon leads the way](https://doi.org/10.1093/jxb/ers329) | Review | EPMC |
| 18 | [Bélanger et al. 2003, Si and wheat powdery mildew](https://doi.org/10.1094/PHYTO.2003.93.4.402) | Primary | EPMC |
| 19 | [Reynolds et al. 2009, Si and herbivorous insects](https://doi.org/10.1111/j.1744-7348.2009.00348.x) | Review | EPMC |
| 20 | [Wang et al. 2013, The critical role of potassium in plant stress response](https://doi.org/10.3390/ijms14047370) | Review | EPMC |
| 21 | [Harman et al. 2004, Trichoderma species](https://doi.org/10.1038/nrmicro797) | Review | EPMC |
| 22 | [Kloepper et al. 2004, ISR by Bacillus spp.](https://doi.org/10.1094/PHYTO.2004.94.11.1259) | Review | EPMC |
| 23 | [AMF as biocontrol agents, Microorganisms 2022](https://doi.org/10.3390/microorganisms10071266) | Review | EPMC |
| 24 | [Azadirachtin and stingless bee queens, Chemosphere 2018](https://doi.org/10.1016/j.chemosphere.2018.03.030) | Primary | EPMC |
| 25 | [Compost tea and Pythium damping-off, Phytopathology 2004](https://doi.org/10.1094/PHYTO.2004.94.11.1156) | Primary | EPMC |
| 26 | [WSU CSANR, Unraveling the Brix-Insect Story](https://csanr.wsu.edu/unraveling-the-brix-insect-story/) | Extension (US) | Fetched |
| 27 | [University of Saskatchewan, Epsom salts are not recommended](https://gardening.usask.ca/articles-and-lists/articles-healthysoils/epsom-salts-are-not-recommended-for-tomatos.php) | Extension (CA) | Fetched |
| 28 | [Organic Research Centre, BCSR literature review](https://www.organicresearchcentre.com/wp-content/uploads/2022/01/Base-Cation-Saturation-Ratio-BCSR-based-on-the-work-of-W.A.-Albrecht_literature-review.pdf) | Review (NGO) | Fetched |
| 29 | [UC IPM Pest Management Guidelines, tomato](https://ipm.ucanr.edu/agriculture/tomato/early-blight/) | Extension (US) | Fetched |
| 30 | [UC IPM PMG, potato late blight](https://ipm.ucanr.edu/agriculture/potato/late-blight/) | Extension (US) | Fetched |
| 31 | [UC IPM PMG, potato common scab](https://ipm.ucanr.edu/agriculture/potato/common-scab/) | Extension (US) | Fetched |
| 32 | [UC IPM PMG, cucurbit powdery mildew](https://ipm.ucanr.edu/agriculture/cucurbits/powdery-mildew/) | Extension (US) | Fetched |
| 33 | [UC IPM PMG, apple scab](https://ipm.ucanr.edu/agriculture/apple/apple-scab/) | Extension (US) | Fetched |
| 34 | [UC IPM PMG, apple fire blight](https://ipm.ucanr.edu/agriculture/apple/fire-blight/) | Extension (US) | Fetched |
| 35 | [UC IPM PMG, grape powdery mildew](https://ipm.ucanr.edu/agriculture/grape/powdery-mildew/) | Extension (US) | Fetched |
| 36 | [UC IPM PMG, citrus Asian citrus psyllid](https://ipm.ucanr.edu/agriculture/citrus/asian-citrus-psyllid/) | Extension (US) | Fetched |
| 37 | [UC IPM PMG, strawberry Botrytis](https://ipm.ucanr.edu/agriculture/strawberry/botrytis-fruit-rot/) | Extension (US) | Fetched |
| 38 | [UC IPM PMG, lettuce downy mildew](https://ipm.ucanr.edu/agriculture/lettuce/downy-mildew/) | Extension (US) | Fetched |
| 39 | [UC IPM Pest Note 7401, aphids](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7401.html) | Extension (US) | Fetched |
| 40 | [UC IPM Pest Note 7405, spider mites](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7405.html) | Extension (US) | Fetched |
| 41 | [UC IPM Pest Note 7429, thrips](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7429.html) | Extension (US) | Fetched |
| 42 | [UC IPM Pest Note 7409, whiteflies](https://ipm.ucanr.edu/PMG/PESTNOTES/pn7409.html) | Extension (US) | Fetched |
| 43 | [Crop Protection Network, gray leaf spot of corn](https://cropprotectionnetwork.org/encyclopedia/gray-leaf-spot-of-corn) | Extension consortium (US) | Fetched |
| 44 | [Crop Protection Network, common rust of corn](https://cropprotectionnetwork.org/encyclopedia/common-rust-of-corn) | Extension consortium (US) | Fetched |
| 45 | [Crop Protection Network, northern corn leaf blight](https://cropprotectionnetwork.org/encyclopedia/northern-corn-leaf-blight-of-corn) | Extension consortium (US) | Fetched |
| 46 | [Crop Protection Network, tar spot](https://cropprotectionnetwork.org/encyclopedia/tar-spot-of-corn) | Extension consortium (US) | Fetched |
| 47 | [Crop Protection Network, fusarium head blight of wheat](https://cropprotectionnetwork.org/encyclopedia/fusarium-head-blight-of-wheat) | Extension consortium (US) | Fetched |
| 48 | [Crop Protection Network, frogeye leaf spot](https://cropprotectionnetwork.org/encyclopedia/frogeye-leaf-spot-of-soybean) | Extension consortium (US) | Fetched |
| 49 | [Crop Protection Network, sudden death syndrome](https://cropprotectionnetwork.org/encyclopedia/sudden-death-syndrome-of-soybean) | Extension consortium (US) | Fetched |
| 50 | [LSU AgCenter, rice diseases](https://www.lsuagcenter.com/topics/crops/rice/diseases) | Extension (US) | Fetched |
| 51 | [IITA/CGIAR, Pests and Diseases of Cassava](https://cgspace.cgiar.org/bitstreams/e4f234f2-ad73-4579-9485-7e93c2d1b8fc/download) | Research institute | Fetched |
| 52 | [BC Ministry of Agriculture, Phytophthora blight of cucurbits and pepper](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/animal-and-crops/plant-health/disease-factsheets/field-vegetables/phytophthora_blight_of_cucurbits_and_pepper.pdf) | Government (CA) | Fetched |
| 53 | [Wyoming Extension, stripe rust of wheat](https://wyoextension.org/agpubs/pubs/B-1345-stripe-rust_web.pdf) | Extension (US) | Fetched |
| 54 | [Connecticut Agricultural Experiment Station, black rot of brassicas](https://portal.ct.gov/-/media/caes/fact-sheets/black-rot-of-brassicas.pdf) | State agency | Fetched |
| 55 | [UMD Extension, clubroot](https://www.extension.umd.edu/resource/club-root-found-brassica-crops) | Extension (US) | Fetched |
| 56 | [UConn IPM, black rot on cole crop transplants](https://ipm.cahnr.uconn.edu/black-rot-on-cole-crop-transplants/) | Extension (US) | Fetched |

## Appendix B — Known gaps and unverified items

Recorded so the next pass can close them rather than rediscovering them.

1. **Application rates.** Every rate in §3.2 is marked `unverified`. They are widely cited field ranges, not values I confirmed against a fetched extension publication. Do not ship them as authoritative; wire them to a soil-test-driven recommendation instead.
2. **EU and Australian organic listings.** §3.1 covers the US NOP rules from primary text. EU 2018/848 and Australian certifier schedules were not fetched; the caveat is stated but the specifics are unverified.
3. **Citrus greasy spot.** A UF/IFAS EDIS bulletin was located but returned 403, so no entry was written.
4. **Colorado potato beetle, diamondback moth, soybean aphid.** Candidate sources were paywalled or returned errors, so these pests were omitted rather than written from memory.
5. **Montana State nutrient-disorder module (4449-9).** Host resolution failed; the Arizona key and Penn State key cover the same ground.
6. **Quantitative thresholds** (critical tissue concentrations, EC damage thresholds by crop) are deliberately absent — they are crop-, cultivar- and laboratory-method-specific, and a generic number would be worse than no number.
7. **Baking soda dose-response** — the claim that sodium bicarbonate is inferior to potassium bicarbonate is supported by the organic listing and by general salt physiology, but I did not verify a head-to-head efficacy trial. Marked accordingly.

## Appendix C — Provenance

Prepared as the agronomic evidence layer for the offline pest/disease/mineral diagnostic system. Sections 1–3 and 5–6 are written from fetched extension, government and peer-reviewed sources; section 4 profiles are anchored to the crop compendia in Appendix A, with predisposing-factor statements graded because most of those links are inference rather than trial evidence. No code or other documentation was modified. The machine-readable companion is `data/knowledge/reference_notes.json`.
