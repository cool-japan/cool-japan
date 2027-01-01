[English](https://github.com/cool-japan/cool-japan/blob/main/README.md) | **日本語**

![SLoC](https://img.shields.io/badge/SLoC-~40M-blue)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
[![Discussions](https://img.shields.io/badge/Discussions-%F0%9F%92%AC-blue?logo=github&style=flat)](https://github.com/cool-japan/cool-japan/discussions)

# COOLJAPAN

**COOLJAPAN Rust エコシステム — Rust でつくる、主権を手放さないソフトウェア基盤**

同じソフトウェアを、同じコマンドで、Linux、macOS、Windows、コンテナ、WebAssembly のどこでも動かせます。特定の OS、クラウド、ベンダーに縛られません。
科学技術計算、メディア、AI、セマンティックウェブ、形式検証、システムソフトウェアまでを、ピュア Rust で作り直しています。

目標は移植性だけではありません。計算、データ、実行環境を利用者の手元に置き、ソフトウェアを自分で動かし、調べ、変更し、再現し、配備できること。これを私たちは「主権（sovereignty）」と呼んでいます。

- **規模**: 75以上のプロジェクト、1,100以上のクレート、約4,000万行の Rust（最新の数字は[英語版](https://github.com/cool-japan/cool-japan/blob/main/README.md)にあります）
- **ライセンス**: 大半は Apache-2.0 で無償です。一部は[本番利用にスポンサーシップが必要な BSL-1.1](#bsl)、7製品は[商用ライセンス](#licensed)です
- **日本語サイト**: [ja.cooljapan.tech](https://ja.cooljapan.tech/)

---

<a id="kitasan"></a>

### 👤 KitaSan とは — なぜこれを作っているのか

COOLJAPAN は、**KitaSan**（Apache Software Foundation の最初の個人スポンサーで、2003年に Apache Newsletter を創刊）が、ベンチャーキャピタルの出資も企業の後援も受けずに、独立して開発しています。

私は東南アジアの、支援の行き届かない地域で暮らしています。開発のかたわら、地元の初等教育を私費で支援し、公的な支えが足りない場所で、子どもたちが読み書きと算数の基礎を身につけ、学ぶ場所を得られるよう手伝っています。

4,000万行の Rust エコシステムの保守も、現地での草の根の教育活動も、善意だけでは続けられません。下記の[商用ライセンス](#licensed)と[スポンサーシップ](#sponsor)があるのはそのためです。この基盤と教育活動の両方を、独立したまま、期限を区切らず、長く続けていくための支えになっています。

---

<a id="browser"></a>

### 🌐 ブラウザで試す

ピュア Rust を WebAssembly にしたものです。インストールも登録も要りません。

- **[OxiSky 空中散歩](https://sky.cooljapan.tech/ja/)** — 日本の街の上を自由に飛べる無料の 3D 地図です。PLATEAU の 3D 都市モデルと国土地理院の航空写真・標高を使い、海面上昇、見通し、地形も調べられます。Windows 版と Linux 版もあります

  [![OxiSky で見た夕方の新宿上空と、地図の解析のパネル](assets/oxisky-shinjuku-ja.webp)](https://sky.cooljapan.tech/ja/)

- **[OxiGIS](https://gis.cooljapan.tech/)**（英語） — ブラウザのタブで動く本格的な GIS アプリケーション

  [![OxiGIS で日本全体から東京駅までズームする動画](assets/oxigis-tokyo-ja.webp)](https://gis.cooljapan.tech/)

- **[COOLJAPAN Playground](https://play.cooljapan.dev/)**（英語） — SciRS2、OxiFFT、OxiGeo、OxiMedia、OxiHuman、OxiArc、OxiZ、MeCrab の短いデモ
- **[BALLSTORM](https://ballstorm.cooljapan.tech/)**（英語） — ボールが嵐のように増えるブロック崩し。オフラインでも遊べます

#### 仕事で使うアプリ

10本とも日本語で使えます。計算と画面での表示は無料です。自分のデータの結果を書き出すときに、ライセンスキーを使います。
[アプリの一覧](https://cooljapan.tech/wasm/) · [価格](https://cooljapan.tech/wasm/terms/#prices)

| アプリ | できること | 使っている技術 |
|---|---|---|
| [組めない理由まで出す勤務表](https://shift.cooljapan.tech/) | 職員・希望・規則から勤務表を作ります。組めないときは、ぶつかっている希望と規則を示します | OxiZ |
| [蓄電所の収支 再計算](https://bess.cooljapan.tech/) | 日本の市場ルールのもとで、系統用蓄電所の年間収入、回収年数、IRR を計算します | OxiGrid |
| [出来形の面管理チェック](https://dekigata.cooljapan.tech/) | 3次元設計データと点群の較差を計算し、規格値と比べます | OxiGeo、OxiXML |
| [窓の日照・眺め・浸水深](https://sunwind.cooljapan.tech/) | 日本の住所、階、窓の向きから、直射日光の時間、眺め、ハザードマップの浸水深を計算します | OxiSky、OxiEphemeris |
| [数式発見機](https://formula.cooljapan.tech/) | 測定データの表から、それを表す短い式を探します | Phop |
| [STL を本物の CAD 面の STEP に変換](https://stl2step.cooljapan.tech/) | 機械部品の STL の三角形を、平面や円筒などの CAD 面に置き換えます | OxiCAD |
| [映像・音声の納品前検査](https://qc.cooljapan.tech/) | ラウドネス、点滅、信号レベル、黒画面や無音を納品前に調べます | OxiMedia |
| [EUDR 区画チェック](https://eudr.cooljapan.tech/) | 仕入先の生産区画を、森林とその消失を示す公開の地図と照合します | OxiGeo |
| [DICOM の非識別化と顔の除去](https://deid.cooljapan.tech/) | CT・MR の検査から個人を識別する情報と顔を取り除きます。人が確認してから書き出します | OxiMed |
| [Verilog からチップのレイアウトまで](https://chip.cooljapan.tech/) | 小さなデジタル回路を、ゲート、配置、配線、GDSII ファイルまで追えます。授業向けで、発注用ではありません | OxiEDA |

---

<a id="oss"></a>

### 🚀 主なプロジェクト — オープンソース

リンク先のリポジトリとデモは、「勤務表」を除いて主に英語です。

| 分野 | プロジェクト | 説明 | デモ | リンク |
|---|---|---|---|---|
| **科学技術計算** | SciRS2 | NumPy / SciPy / scikit-learn を置き換える総合ライブラリ（約300万行） | [Interpolate](https://play.cooljapan.dev/interpolate) · [Tomography](https://play.cooljapan.dev/tomo) | [→](https://github.com/cool-japan/scirs) |
| **LLM** | OxiBonsai | PrismML Bonsai モデル向けの、1ビット（2ビット未満）LLM 推論エンジン。画像生成（IMAGEN）にも対応 | — | [→](https://github.com/cool-japan/oxibonsai) |
| **GPU（CUDA）** | OxiCUDA | NVIDIA CUDA Toolkit のソフトウェアスタックを、型安全・メモリ安全な Rust で実装 | — | [→](https://github.com/cool-japan/oxicuda) |
| **メディア・画像認識** | OxiMedia | FFmpeg と OpenCV の代替（108クレート、約300万行） | [OxiScope](https://cooljapan.tech/oxiscope/) · [OxiLink](https://oxilink.cooljapan.tech/) · [Playground](https://play.cooljapan.dev/media) · [納品前検査](https://qc.cooljapan.tech/) | [→](https://github.com/cool-japan/oximedia) |
| **地理空間** | OxiGeo | ピュア Rust の地理空間データ処理エンジン。クラウドネイティブで、座標参照系とデータ形式に幅広く対応 | [GeoLab](https://cooljapan.tech/geolab/) · [GeoSentinel](https://cooljapan.tech/geosentinel/) · [GeoVault](https://cooljapan.tech/geovault/) · [GeoParquet Live](https://cooljapan.tech/geoparquet/) · [Playground](https://play.cooljapan.dev/geo) | [→](https://github.com/cool-japan/oxigeo) |
| **ディープラーニング** | ToRSh | PyTorch 互換のフレームワーク。シャーディングを標準で備えます | — | [→](https://github.com/cool-japan/torsh) |
| **セマンティックウェブ・AI 推論** | OxiRS | セマンティックウェブ、SPARQL 1.2、GraphQL、デジタルツインの基盤（Apache Jena の代替） | [EcoLOD](https://ecolod.org/) | [→](https://github.com/cool-japan/oxirs) |
| **科学技術計算** | QuantRS2 | 量子コンピューティングのフレームワーク | — | [→](https://github.com/cool-japan/quantrs) |
| **法律** | Legalis-RS (legalis) | 法令の構文解析、分析、シミュレーション（リーガル DX） | — | [→](https://github.com/cool-japan/legalis) |
| **XML** | OxiXML | XSLT 3.0 / XQuery / XSD 1.1 / RELAX NG / Schematron / XMLDSig / XSL-FO / RDF 1.2 / Turtle / RDF-XML / JSON-LD / RDFa / SVG / 正規化 / SPARQL のピュア Rust ライブラリ群 | — | [→](https://github.com/cool-japan/oxixml) |
| **XML/PDF** | FOP Rust (fop) | Apache FOP のコマンドラインと互換の、独立したピュア Rust 製 XSL-FO プロセッサ。XSL-FO 文書や、XML と XSLT スタイルシートを、JVM なしで PDF（タグ付き PDF も可）、SVG、PostScript、PNG、JPEG、テキストに変換します | — | [→](https://github.com/cool-japan/fop) |
| **圧縮・アーカイブ** | OxiArc | zlib / zstd / brotli / xz / libarchive を C も FFI も使わずに置き換えます（DEFLATE、Zstd、Brotli、LZMA、LZH、ZIP、TAR） | [Playground](https://play.cooljapan.dev/arc) | [→](https://github.com/cool-japan/oxiarc) |
| **形式検証** | OxiLean | メモリ安全な対話的定理証明器（Lean 4 に着想） | — | [→](https://github.com/cool-japan/oxilean) |
| **形式検証** | OxiZ | 高性能な SMT ソルバ（Z3 の代替） | [Playground](https://play.cooljapan.dev/oxiz) · [勤務表](https://shift.cooljapan.tech/) | [→](https://github.com/cool-japan/oxiz) |
| … | ほか50以上 | 全体は [ja.cooljapan.tech](https://ja.cooljapan.tech/) にあります | — | — |

**OxiRS の応用事例**

- **[wik.jp](https://wik.jp/)** — 日本に関する Linked Open Data の永続 URI サービス。現行法令、学校、産業分類、市区町村などを検索でき、SPARQL、GraphQL、MCP でも使えます
- **[laos.jp](https://laos.jp/)** — ラオスデータポータル。県、民族、言語、遺産、経済特区、法令などの Linked Open Data（laos.world）を日本語で閲覧できます

---

<a id="bsl"></a>

### 🔑 主なプロジェクト — BSL-1.1（本番利用にはスポンサーシップが必要）

ソースを公開していますが、オープンソースではありません。評価などの非本番利用は無償で、[crates.io](https://crates.io/) から入手できます。本番利用には[スポンサーシップ](#sponsor)が必要です。各版は、それぞれの Change Date に Apache-2.0 になります。リンク先は英語です。

| 分野 | プロジェクト | 説明 | デモ | リンク |
|---|---|---|---|---|
| **科学技術計算** | OxiPhysics | 統合物理エンジン（Bullet / OpenFOAM / LAMMPS / CalculiX の代替） | — | [→](https://cooljapan.tech/bsl/oxiphysics/) |
| **LLM** | OxiLLaMa | ピュア Rust の LLM 推論エンジン（llama.cpp の代替） | — | [→](https://cooljapan.tech/bsl/oxillama/) |
| **GIS** | OxiGIS | デスクトップとブラウザで動く GIS アプリケーション。C / C++ / Python の FFI を使いません | [OxiGIS](https://gis.cooljapan.tech/) | [→](https://cooljapan.tech/bsl/oxigis/) |
| **秘密計算** | AmateRS | 完全準同型暗号（FHE）を備えた分散データベース。サーバーに平文を見せずに、暗号化したまま検索と計算ができます | — | [→](https://cooljapan.tech/bsl/amaters/) |
| **デジタルヒューマン** | OxiHuman | プライバシーを重視したパラメトリック人体生成器（WASM / WebGPU） | [BodyLab](https://cooljapan.tech/bodylab/) · [Playground](https://play.cooljapan.dev/human) | [→](https://cooljapan.tech/bsl/oxihuman/) |
| **デジタルヒューマン** | OxiGAF | 単眼の動画から Gaussian アバターを再構成 | — | [→](https://cooljapan.tech/bsl/oxigaf/) |
| **ピュア Rust デモ（EML）** | Phop | データから数式を見つける、微分可能な記号的発見エンジン | [数式発見機](https://formula.cooljapan.tech/) | [→](https://cooljapan.tech/bsl/phop/) |
| **行政（GovTech）** | OxigenAI | デジタル庁の政府 AI 法制執務支援システム「源内（GenAI）」を、Legalis-RS と OxiZ を使って再実装 | — | [→](https://cooljapan.tech/bsl/oxigenai/) |
| **天体暦** | OxiEphemeris | クリーンルーム実装の天体暦エンジン（特に占星術向け） | — | [→](https://cooljapan.tech/bsl/oxiephemeris/) |
| **ロボット OS** | AstRS | ロボット向けのデータフロー・ミドルウェア（ROS2 の代替） | — | [→](https://cooljapan.tech/bsl/astrs/) |
| **リアルタイム信号処理** | Kizzasi | 音声、センサー、ロボット、映像の連続ストリームを扱う信号予測器（AGSP） | — | [→](https://cooljapan.tech/bsl/kizzasi/) |
| **形式検証** | cargo-formal | Rust のクレートを `cargo formal` で形式検証する Cargo サブコマンド。OxiZ と OxiLean を使用 | — | [→](https://cooljapan.tech/cargo-formal/) |
| … | ほかの BSL-1.1 プロジェクト | 一覧と条件は [cooljapan.tech/bsl](https://cooljapan.tech/bsl/) にあります | — | — |

---

<a id="licensed"></a>

### 🏭 ライセンス製品

次の7製品は商用ライセンスで提供しています。価格は公開しており、商談は不要です。有償の30日間評価では全ソースを確認でき、評価費用はライセンス料に全額充当します。製品ページは英語です。

| 製品 | 領域 | 価格 | デモ |  |
| --- | --- | --- | --- | --- |
| **OxiAutoRS** | AUTOSAR Classic + Adaptive | $40k/年〜 | — | [→](https://autors.cooljapan.tech/) |
| **OxiMed** | DICOM · FHIR · IEC 62304 エビデンス | $48k/年〜 | [DICOM の非識別化](https://deid.cooljapan.tech/) | [→](https://med.cooljapan.tech/) |
| **OxiCAD** | B-Rep ジオメトリカーネル | $60k/年〜 | [STL から STEP へ](https://stl2step.cooljapan.tech/) | [→](https://cad.cooljapan.tech/) |
| **OxiAero** | DO-178C エビデンスツール | 応相談 | — | [→](https://aero.cooljapan.tech/) |
| **OxiEDA** | RTL から GDSII まで | 応相談 | [Verilog からレイアウトへ](https://chip.cooljapan.tech/) | [→](https://eda.cooljapan.tech/) |
| **Oxi3D** | 空間処理 · テセレーション · 点群 | 応相談 | — | [→](https://3d.cooljapan.tech/) |
| **OxiCAR** | 自動運転シミュレーション | 応相談 | — | [→](https://car.cooljapan.tech/) |

各製品ページには、その製品に不足している点をファイル単位で明記しています。まず会議ではなく、ソースコードから。

---

<a id="sponsor"></a>

### 🤝 スポンサーシップと商用サポート

[GitHub Sponsors](https://github.com/sponsors/cool-japan) から、Apache-2.0 のエコシステムの開発を支援できます。BSL-1.1（`BUSL-1.1`）のプロジェクトを本番で使うためのスポンサーシップも、ここから申し込めます。

| 区分 | 月額 | 本番利用できる BSL プロジェクト | そのほかの内容 |
|---|---|---|---|
| **Ecosystem & Tooling Partner** | **$1,500** | 1プロジェクト（例: cargo-formal） | ピュア Rust 基盤の継続的な保守、ロードマップへの意見、スポンサー名の掲載 |
| **Commercial Support Partner** | **$4,500** | 書面で指定した5プロジェクトまで | 開発とレビュー 月10時間まで、優先対応、四半期ごとの報告 |
| **Strategic Support Partner** | **$12,000** | BSL の全プロジェクト | 専任の開発 月40時間まで、月次の作業会議、リリース前のビルド |

**本番利用とみなすもの**

- 商用での利用
- BSL のプロジェクトに依存するソフトウェアの公開（GitHub の公開リポジトリや crates.io など）。商用かどうかを問いません

> この節は要約です。条件は、お使いになる版に同梱の `LICENSE` ファイルが定めます。この文書と `LICENSE` が異なるときは、`LICENSE` が正となります。詳しくは [cooljapan.tech/bsl](https://cooljapan.tech/bsl/)（英語）をご覧ください。

---

<a id="articles"></a>

### 📰 第三者による記事（英語）

- **2026-05** — [1-Bit LLMs in Pure Rust — A field report from OxiBonsai v0.1.3](https://nazquadri.com/blog/everyday-thoughts/oxibonsai-1-bit-pure-rust/) · Naz Quadri
- **2026-08** — [Local Inference Engine: OxiBonsai](https://discuss.4d.com/t/local-inference-engine-oxibonsai/39077) · 4D Developer Community
- **2026-10** — [The Rust Revolution Missed a Spot: Unveiling OxiRS for Next-Gen Knowledge Systems](https://medium.com/@monikasinghal713/the-rust-revolution-missed-a-spot-unveiling-oxirs-for-next-gen-knowledge-systems-2ca0f1faf951) · Monika Singhal
- **2026-11** — [The Pure Rust GIS Revolution: Unraveling Its True Lineage and Unmatched Power](https://medium.com/@monikasinghal713/the-pure-rust-gis-revolution-unraveling-its-true-lineage-and-unmatched-power-10633f9a7eb1) · Monika Singhal

[すべての記事](https://cooljapan.tech/articles)

COOLJAPAN について書いた記事があれば、[issue](https://github.com/cool-japan/cool-japan/issues) か contact@cooljapan.tech でリンクをお知らせください。日本語の記事も歓迎します。

---

<a id="resources"></a>

### 📚 リンク集

- **日本語サイト**: [ja.cooljapan.tech](https://ja.cooljapan.tech/)
- **公式技術ブログ**（英語）: [blog.cooljapan.tech](https://blog.cooljapan.tech)
- **開発の背景**（英語）: [Why We Rebuilt 40 Million Lines of the AI & Scientific Stack in 100% Pure Rust](https://medium.com/@kitasanio/why-we-rebuilt-40-million-lines-of-the-ai-scientific-stack-in-100-pure-rust-and-why-its-now-c455dfec3911)
- **Medium**（英語、リリース告知と開発の考え方）: [kitasanio.medium.com](https://kitasanio.medium.com)
- **LinkedIn**: [KitaSan](https://www.linkedin.com/in/tetsuya)
- **お問い合わせ**: contact@cooljapan.tech
