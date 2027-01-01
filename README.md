**English** | [日本語](https://github.com/cool-japan/cool-japan/blob/main/README_ja.md)

![Crates](https://img.shields.io/badge/crates-1116-orange)
![SLoC](https://img.shields.io/badge/SLoC-~40M-blue)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
[![Discussions](https://img.shields.io/badge/Discussions-%F0%9F%92%AC-blue?logo=github&style=flat)](https://github.com/cool-japan/cool-japan/discussions)
[![Medium](https://img.shields.io/badge/Read_the_Story-Why_40M_SLoC_in_Pure_Rust-000000?logo=medium&logoColor=white)](https://medium.com/@kitasanio/why-we-rebuilt-40-million-lines-of-the-ai-scientific-stack-in-100-pure-rust-and-why-its-now-c455dfec3911)

# COOLJAPAN

**COOLJAPAN Rust Ecosystem — Sovereign software infrastructure built in Rust.**

Run the same software, with the same commands, across Linux, macOS, Windows, containers, and WebAssembly — without being locked into a specific OS, cloud, or vendor.
We are rebuilding the entire scientific, media, AI, semantic web, formal verification, and systems stack in pure Rust — so AI agents and critical software can run anywhere with full sovereignty.

**Sovereignty by design.**

We build a comprehensive Rust-native software ecosystem designed to keep computation, data, and execution under the user's control.

The goal is not merely portability. It is sovereignty: the ability to run, inspect, modify, reproduce, and deploy software across environments without surrendering control to a particular platform, cloud, or vendor.

**Same software. Same commands. Your infrastructure. Your control.**

---

### 👤 Who is KitaSan — and Why This Exists

COOLJAPAN is built independently by **KitaSan** (the first individual sponsor of the Apache Software Foundation and founder of the Apache Newsletter in 2003), without VC backing or corporate sponsorship.

Alongside building this stack, I live in an underserved region of Southeast Asia and personally fund and support local primary school education — helping children gain foundational literacy, arithmetic, and learning spaces where public resources fall short.

Maintaining a 40-million-line sovereign Rust ecosystem and sustaining grassroots educational work on the ground cannot run on goodwill alone. That is why the commercial licences and sponsorships below exist: they keep both the infrastructure and the educational work independent, open-ended, and sustainable over the long term.

---

### 🏭 Licensed Products

Most of this ecosystem is Apache-2.0 and free. Seven vertical workspaces are licensed, priced in public, with paid 30-day full-source evaluation, credited in full against a licence, and no sales call required.

| Product | Domain | Price | Demo |  |
| --- | --- | --- | --- | --- |
| **OxiAutoRS** | AUTOSAR Classic + Adaptive | from $40k/yr | — | [→](https://autors.cooljapan.tech/) |
| **OxiMed** | DICOM · FHIR · IEC 62304 evidence | from $48k/yr | [DICOM de-identification](https://deid.cooljapan.tech/) | [→](https://med.cooljapan.tech/) |
| **OxiCAD** | B-Rep geometry kernel | from $60k/yr | [STL to STEP](https://stl2step.cooljapan.tech/) | [→](https://cad.cooljapan.tech/) |
| **OxiAero** | DO-178C evidence tooling | on request | — | [→](https://aero.cooljapan.tech/) |
| **OxiEDA** | RTL to GDSII | on request | [Verilog to chip layout](https://chip.cooljapan.tech/) | [→](https://eda.cooljapan.tech/) |
| **Oxi3D** | Spatial · tessellation · point cloud | on request | — | [→](https://3d.cooljapan.tech/) |
| **OxiCAR** | Autonomous driving simulation | on request | — | [→](https://car.cooljapan.tech/) |

Each page states its own gaps by file. Start with the source, not a meeting.

---

### 🤝 Sponsorship & Commercial Support

Support the ongoing development of the Apache-2.0 ecosystem, or secure commercial production licences for **BSL-1.1 (`BUSL-1.1`)** crates and dedicated engineering hours via [GitHub Sponsors](https://github.com/sponsors/cool-japan):

| Tier | Monthly | Focus & Deliverables |
|---|---|---|
| **Ecosystem & Tooling Partner** | **$1,500** | Production use of one BSL project (e.g., cargo-formal), sustained maintenance for 100% Pure Rust infrastructure, roadmap input, public recognition |
| **Commercial Support Partner** | **$4,500** | Production use of up to five BSL projects, those you name to us in writing, up to 10 hrs/mo engineering & review, priority triage, quarterly briefing |
| **Strategic Support Partner** | **$12,000** | Production use of every BSL project, up to 40 hrs/mo dedicated engineering, monthly working session, pre-release builds |

> **BSL-1.1 Crates & Evaluation:** Selected crates (`cargo-formal` and the others in [their own table below](#-core-projects--bsl-11-sponsor-only-for-production-use)) are licensed under **BUSL-1.1** (converting automatically to Apache-2.0 on the change date). While their GitHub repositories remain private, full packages are published on [crates.io](https://crates.io/) for free evaluation and non-production use. Production use requires a sponsorship at one of the tiers above. Any commercial use counts as production use, and so does publishing software that depends on a BSL project (for example in a public GitHub repository or on crates.io), commercial or not. The `LICENSE` file shipped with each version governs; see also [cooljapan.tech/bsl](https://cooljapan.tech/bsl/). No sales calls required.

---

### 📊 Ecosystem at a Glance (November 2026)
- **Total crates**: 1100+ (and growing daily)
- **Total Rust SLoC**: ~40 million (Mostly the same as Linux Kernel) (OSS: 30M + Licensed / BSL: 10M SLoC)
- **Total Rust Files**: 100,000+
- **Passing tests**: 400,000+
- **Projects**: 75+ production-grade libraries
- **All projects**: 100% `fail0` + `Clippy0` enforced

**One of the largest pure-Rust sovereignty stacks in history.**

---

### 🌐 Try It in Your Browser

Pure Rust compiled to WebAssembly. Nothing to install, no account.

- **[OxiSky](https://sky.cooljapan.tech/)** — fly over the cities of Japan in 3D (WebGPU/WebGL2): PLATEAU city models with GSI aerial photos and elevation, plus sea-level, viewshed & terrain analysis. Free to use, in 20 languages, also for Windows & Linux

  [![OxiSky: Shinjuku, Tokyo, from the air at sunset, with the map analysis panel](assets/oxisky-shinjuku.webp)](https://sky.cooljapan.tech/)

- **[OxiGIS](https://gis.cooljapan.tech/)** — a full GIS application in a browser tab

  [![OxiGIS: a westward tour from Bangkok to Greenwich (animation)](assets/oxigis-tour.webp)](https://gis.cooljapan.tech/)

- **[COOLJAPAN Playground](https://play.cooljapan.dev/)** — short demos of SciRS2, OxiFFT, OxiGeo, OxiMedia, OxiHuman, OxiArc, OxiZ and MeCrab
- **[BALLSTORM](https://ballstorm.cooljapan.tech/)** — a brick breaker with a storm of balls, also offline

**Apps for work.** Calculating and viewing results are free. Saving results from your own data needs a licence key: [all apps](https://cooljapan.tech/wasm/en/) · [prices](https://cooljapan.tech/wasm/terms/en/#prices)

| App | What it does | Built on |
|---|---|---|
| [STL to STEP](https://stl2step.cooljapan.tech/) | Turns the triangles of a mechanical part into real CAD faces | OxiCAD |
| [Video and audio check](https://qc.cooljapan.tech/) | Loudness, flashes, signal levels, black pictures and silence, before delivery | OxiMedia |
| [EUDR plot check](https://eudr.cooljapan.tech/) | Compares supplier plots with public maps of forest and forest loss | OxiGeo |
| [DICOM de-identification](https://deid.cooljapan.tech/) | Removes identifying data and the face from CT and MR studies, with review by a person | OxiMed |
| [From Verilog to a chip layout](https://chip.cooljapan.tech/) | Follows a small digital circuit to gates, placement, wires and a GDSII file, for the classroom | OxiEDA |
| [Sun, view and flood depth](https://sunwind.cooljapan.tech/) | For a window in Japan: hours of direct sun, the view, flood depth on the hazard maps | OxiSky, OxiEphemeris |
| [Shift roster](https://shift.cooljapan.tech/) 🇯🇵 | Builds a staff roster, or names the wishes and rules that contradict each other | OxiZ |
| [Battery storage returns](https://bess.cooljapan.tech/) 🇯🇵 | Revenue, payback and IRR of a grid battery under the Japanese market rules | OxiGrid |
| [As-built surface check](https://dekigata.cooljapan.tech/) 🇯🇵 | Compares a point cloud with the design surface and the Japanese tolerances | OxiGeo, OxiXML |
| [Formula finder](https://formula.cooljapan.tech/) 🇯🇵 | Looks for a short formula behind a table of measurements | Phop |

🇯🇵 = in Japanese only

---

### 🚀 Core Projects — Open Source

| Category | Project | Description | Demo | Link |
|---|---|---|---|---|
| **Scientific Computing** | SciRS2 | Complete NumPy/SciPy/scikit-learn replacement (~3M SLoC) | [Interpolate](https://play.cooljapan.dev/interpolate) · [Tomography](https://play.cooljapan.dev/tomo) | [→](https://github.com/cool-japan/scirs) |
| **LLM** | OxiBonsai | Pure Rust 1-Bit (Sub-2-Bit) LLM Inference Engine + IMAGEN for PrismML Bonsai Models | — | [→](https://github.com/cool-japan/oxibonsai) |
| **GPU (CUDA)** | OxiCUDA | NVIDIA CUDA Toolkit software stack with type-safe, memory-safe Rust code | — | [→](https://github.com/cool-japan/oxicuda) |
| **Media & Computer Vision** | OxiMedia | FFmpeg + OpenCV replacement (108 crates)  (~3M SLoC) | [OxiScope](https://cooljapan.tech/oxiscope/) · [OxiLink](https://oxilink.cooljapan.tech/) · [Playground](https://play.cooljapan.dev/media) · [Delivery check](https://qc.cooljapan.tech/) | [→](https://github.com/cool-japan/oximedia) |
| **Geospatial** | OxiGeo | Pure Rust geospatial data processing engine — cloud-native, full CRS & format support | [GeoLab](https://cooljapan.tech/geolab/) · [GeoSentinel](https://cooljapan.tech/geosentinel/) · [GeoVault](https://cooljapan.tech/geovault/) · [GeoParquet Live](https://cooljapan.tech/geoparquet/) · [Playground](https://play.cooljapan.dev/geo) | [→](https://github.com/cool-japan/oxigeo) |
| **Deep Learning** | ToRSh | PyTorch-compatible framework with native sharding | — | [→](https://github.com/cool-japan/torsh) |
| **Semantic Web & AI Reasoning** | OxiRS | Rust-native platform for Semantic Web, SPARQL 1.2, GraphQL, Digital Twin (Apache Jena replacement) | [EcoLOD](https://ecolod.org/) | [→](https://github.com/cool-japan/oxirs) |
| **Scientific Computing** | QuantRS2 | Full Quantum Computing Framework (QuantRS2) | — | [→](https://github.com/cool-japan/quantrs) |
| **Legal Technology** | Legalis-RS (legalis) | Legal statute parser, analyzer & simulator (Legal DX) | — | [→](https://github.com/cool-japan/legalis) |
| **XML** | OxiXML | Pure Rust libraries of XSLT 3.0 / XQuery / XSD 1.1 / RELAX NG / Schematron / XMLDSig / XSL-FO / RDF 1.2 / Turtle / RDF-XML / JSON-LD / RDFa / SVG / canonicalization / SPARQL | — | [→](https://github.com/cool-japan/oxixml) |
| **XML/PDF** | FOP Rust (fop) | Independent XSL-FO processor in pure Rust, compatible with the command line of Apache FOP — turns XSL-FO, or XML with an XSLT stylesheet, into PDF (tagged PDF too), SVG, PostScript, PNG, JPEG and plain text, without a JVM | — | [→](https://github.com/cool-japan/fop) |
| **Compression & Archive** | OxiArc | Pure Rust compression & archive stack — zero-C/FFI replacement for zlib / zstd / brotli / xz / libarchive (DEFLATE, Zstd, Brotli, LZMA, LZH, ZIP, TAR) | [Playground](https://play.cooljapan.dev/arc) | [→](https://github.com/cool-japan/oxiarc) |
| **Formal Verification** | OxiLean | Memory-safe Interactive Theorem Prover (Lean 4 inspired) | — | [→](https://github.com/cool-japan/oxilean) |
| **Formal Verification** | OxiZ | High-performance SMT solver (Z3 replacement) | [Playground](https://play.cooljapan.dev/oxiz) · [Shift roster 🇯🇵](https://shift.cooljapan.tech/) | [→](https://github.com/cool-japan/oxiz) |
| ... | 50+ more projects | Full ecosystem overview at [cooljapan.tech](https://cooljapan.tech) | — | — |

---

### 🔑 Core Projects — BSL-1.1 (Sponsor Only for Production Use)

Free to evaluate and for non-production use, from [crates.io](https://crates.io/). Production use needs a [sponsorship](#-sponsorship--commercial-support). Each version becomes Apache-2.0 on its change date.

| Category | Project | Description | Demo | Link |
|---|---|---|---|---|
| **Scientific Computing** | OxiPhysics | Unified physics engine - Bullet/OpenFOAM/LAMMPS/CalculiX replacement | — | [→](https://cooljapan.tech/bsl/oxiphysics/) |
| **LLM** | OxiLLaMa | Pure Rust LLM inference engine — the sovereign alternative to llama.cpp | — | [→](https://cooljapan.tech/bsl/oxillama/) |
| **GIS** | OxiGIS | Pure Rust (100%) Implementation of Full-Stack GIS Interface — a desktop and browser GIS application with zero C/C++/Python FFI | [OxiGIS](https://gis.cooljapan.tech/) | [→](https://cooljapan.tech/bsl/oxigis/) |
| **Confidential Computing** | AmateRS | Distributed database with Fully Homomorphic Encryption (FHE) — run queries and computation directly on encrypted data without ever exposing plaintext to the server | — | [→](https://cooljapan.tech/bsl/amaters/) |
| **Digital Humans** | OxiHuman | Privacy-first parametric human body generator (WASM/WebGPU) | [BodyLab](https://cooljapan.tech/bodylab/) · [Playground](https://play.cooljapan.dev/human) | [→](https://cooljapan.tech/bsl/oxihuman/) |
| **Digital Humans** | OxiGAF | Gaussian avatar reconstruction from monocular video | — | [→](https://cooljapan.tech/bsl/oxigaf/) |
| **Pure Rust Demo (EML)** | Phop | Differentiable symbolic-discovery engine written entirely in pure Rust | [Formula finder 🇯🇵](https://formula.cooljapan.tech/) | [→](https://cooljapan.tech/bsl/phop/) |
| **Government Technology (GovTech)** | OxigenAI | OxigenAI rebuilds the (Japan) Digital Agency's government AI legal system "GenAI", powered by Legalis-RS and OxiZ | — | [→](https://cooljapan.tech/bsl/oxigenai/) |
| **Ephemeris** | OxiEphemeris | A pure-Rust, clean-room astronomical ephemeris engine (esp. for Astrology) | — | [→](https://cooljapan.tech/bsl/oxiephemeris/) |
| **Robot OS** | AstRS | Pure Rust dataflow middleware for the robotic age (Pure Rust alternative to ROS2) | — | [→](https://cooljapan.tech/bsl/astrs/) |
| **Real-time Signal Processing** | Kizzasi | Rust-native AGSP for continuous audio, sensor, robotics & video streams | — | [→](https://cooljapan.tech/bsl/kizzasi/) |
| **Formal Verification** | cargo-formal | Cargo subcommand for formal verification of Rust crates with `cargo formal` ergonomics, powered by OxiZ & OxiLean | — | [→](https://cooljapan.tech/cargo-formal/) |
| ... | More BSL-1.1 projects | Full list with terms at [cooljapan.tech/bsl](https://cooljapan.tech/bsl/) | — | — |

**Full project list** → [Ecosystem Overview](https://cooljapan.tech)

**Latest updates** → [Tech Blog](https://blog.cooljapan.tech)

---

### Monthly COOLJAPAN Article (Third Party) — Call for Articles

Independent write-ups about the COOLJAPAN Pure Rust ecosystem, updated monthly.

Curated by KitaSan — the first individual sponsor of the Apache Software Foundation and the founder of the Apache Newsletter (2003).

- **2026-05** — [1-Bit LLMs in Pure Rust — A field report from OxiBonsai v0.1.3](https://nazquadri.com/blog/everyday-thoughts/oxibonsai-1-bit-pure-rust/) · Naz Quadri
  A hands-on field report: measured decode and prefill throughput across the
  CPU AVX-2 and CUDA backends on real hardware, read through the SIMD kernels
  and error model, and documented three defects. Assesses the source as
  senior-level human Rust, and notes that release count rather than commit
  count is the meaningful activity signal for this codebase.

- **2026-08** — [Local Inference Engine: OxiBonsai](https://discuss.4d.com/t/local-inference-engine-oxibonsai/39077) · 4D Developer Community
  Introduces OxiBonsai as a pure Rust inference engine for PrismML's sub-2-bit
  Bonsai models, noting its OpenAI-compatible server API as a drop-in
  replacement for existing workflows, and its zero C/FFI construction on the
  COOLJAPAN ecosystem.

- **2026-10** — [The Rust Revolution Missed a Spot: Unveiling OxiRS for Next-Gen Knowledge Systems](https://medium.com/@monikasinghal713/the-rust-revolution-missed-a-spot-unveiling-oxirs-for-next-gen-knowledge-systems-2ca0f1faf951) · Monika Singhal
  Explores how the Rust ecosystem previously lacked a native semantic web stack and introduces OxiRS as a memory-safe, zero-C/JVM replacement for legacy platforms like Apache Jena—powering next-generation knowledge graphs, SPARQL 1.2, and AI reasoning.

- **2026-11** — [The Pure Rust GIS Revolution: Unraveling Its True Lineage and Unmatched Power](https://medium.com/@monikasinghal713/the-pure-rust-gis-revolution-unraveling-its-true-lineage-and-unmatched-power-10633f9a7eb1) · Monika Singhal
  Traces the architectural lineage of the COOLJAPAN geospatial stack (OxiGDAL and OxiGIS), illustrating how a 100% Pure Rust implementation eliminates legacy C/C++ GIS dependencies while unlocking native browser-based WASM analytics and memory-safe spatial processing.

📚 **[Full archive → cooljapan.tech/articles](https://cooljapan.tech/articles)**

Written about COOLJAPAN? Open an issue at
[cool-japan/cool-japan/issues](https://github.com/cool-japan/cool-japan/issues)
with the link, or email contact@cooljapan.tech — we'll feature it here.

---

### 📚 Resources

- **Tech Blog** (official): [blog.cooljapan.tech](https://blog.cooljapan.tech)
- **Medium** (release announcements & Philosophy): [kitasanio.medium.com](https://kitasanio.medium.com)
- **Play Ground**: [play.cooljapan.dev](https://play.cooljapan.dev/)
- **LinkedIn**: [KitaSan](https://www.linkedin.com/in/tetsuya) -- LinkedIn Member since Feb. 29th, 2004
- **Main Website**: [cooljapan.tech](https://cooljapan.tech)

---

### 🛠 Get Involved

- Follow the blog for daily release updates

**The Rust sovereignty stack is here.**  
No more C dependencies (in default). No more Python for science. No more cloud lock-in.

---

Made with pure Rust • Always `fail0 + Clippy0`
