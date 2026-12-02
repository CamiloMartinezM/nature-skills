# Patent Disclosure Template Reference (de-identified)

> This is a template for a Chinese CNIPA document. The chapter headings, the header
> block, and the fenced template snippets are the **literal content of the deliverable**
> and stay in Chinese; the guidance around them is in English.

## Contents

- [Document header](#document-header)
- [Chapter 一: technical background and prior art](#chapter-一-technical-background-and-prior-art)
- [Chapter 二: the technical problem to be solved](#chapter-二-the-technical-problem-to-be-solved)
- [Chapter 三: detailed technical solution](#chapter-三-detailed-technical-solution)
- [Chapter 四: advantages over the prior art](#chapter-四-advantages-over-the-prior-art)
- [Chapter 五: key technical points and points to protect](#chapter-五-key-technical-points-and-points-to-protect)
- [Chapter 六: other](#chapter-六-other)
- [De-identification checklist](#de-identification-checklist)
- [What must never enter the delivered body](#what-must-never-enter-the-delivered-body)
- [Formula and parameter consistency checks](#formula-and-parameter-consistency-checks)

This document is a reference for the disclosure's format and chapter content. It is
de-identified and applies across technical fields. Referenced by `disclosure_builder.md`.

---

## Document header

```markdown
# 技术交底书

**案件名称**：[待填写]一种XXX方法及系统

**技术联系人**：
- 姓名：[待填写]
- 电话：[待填写]
- 邮箱：[待填写]

**专利类型**：发明

---

## 注意事项

（1）交底书应使代理人能看懂，尤其是背景技术和详细技术方案，一定要写得全面、清楚、完整；
（2）技术的公开程度，应以本领域普通技术人员不需付出创造性劳动即可进行实施为准。
（3）在与代理人沟通时，对于代理人咨询的技术问题，应给予回答并认真讲解，并且按要求及时正确地补充相应技术材料。
```

When saving into the user's output directory, the **`.md` / `.docx` main filename** must be
**`{normalized case name}_{YYYYMMDDHHmmss}`** (placeholder removal, illegal characters,
truncation, and the timestamp rule are in `disclosure_builder.md` **§7.3**; **every delivery
carries a timestamp**). Avoid a fixed name unrelated to the title.

---

## Chapter 一: technical background and prior art

Heading in the deliverable: `一、介绍相关技术背景，描述与本发明技术最相近的现有技术，并说明该现有技术存在的缺点`

### 1.1 现有技术

- Search channels, link formats, and prohibitions are governed by Step 5
  **`prior_art_search.md`** (not repeated here).
- **检索说明** (put it at the start of 1.1): name the **public databases** and the **search
  terms**. **Do not** write script names such as `cnipa_epub_search.py` or process wording
  such as "search fallback" (see **"How to write the 1.1 检索说明"** in `prior_art_search.md`).
- List entries grouped by **technical direction** (single-label methods, multi-label
  methods, clustering strategies, and so on).
- Each prior-art entry needs: patent number / document identifier, applicant (or source
  institution), technical solution, application scenario, **limitations**, and a
  **public source URL (required)**.
  - **CNIPA `abstract`**: when the Step 5 JSON carries an **`abstract`**, that entry's
    "technical solution" narrative must be written **only after fully understanding the
    abstract** (see **`prior_art_search.md`**). Never paste long stretches of the official
    abstract into the disclosure body.
  - **URL requirement**: as in `prior_art_search.md` — **at least one** publicly reachable
    link per entry, **verified before writing** as live and matching the bibliographic data.
    **Never invent a link.**
  - **Presentation suggestion**: under each direction, give a dedicated line
    「**来源链接**：…」, or add a "链接" column to the table.
- Close with a search summary and the **essential differences between this invention and
  the prior art**.

### 1.2 现有技术存在的缺点

- List them point by point, echoing the limitations in 1.1.
- Foreground the **core deficiency**: the problem the prior art cannot solve.

---

## Chapter 二: the technical problem to be solved

Heading in the deliverable: `二、针对上述缺点，说明本发明所要解决的技术问题`

- Match the shortcomings from chapter one and explain the invention's approach for each.
- Keep it concise; it sets up the detailed solution in chapter three.

---

## Chapter 三: detailed technical solution

Heading in the deliverable: `三、本发明技术方案的详细阐述`

### 3.1 背景

- A generic description of the application scenario (de-identified: class A/B/C, scenario X).
- An overview of the problem addressed and the core innovation.
- If a manual step is involved, state its precondition (for example, samples must have
  distinguishable salient features).

### 3.2 系统框图

- Use **fenced mermaid** (`flowchart TB` / `LR` plus `subgraph` layering is recommended);
  keep module names abstract and generic, avoiding business-specific terms.
- Before final delivery, convert to PNG with **`scripts/disclosure/mermaid_render.py`**,
  which also generates Word **by default**. **No** ASCII text diagram is needed — in Word
  the image is authoritative.
- Keep the layout clearly layered; split into several mermaid diagrams when it gets complex.

**mermaid block-diagram template** (replace the title, module names, and edges; the same
`` ```mermaid `` fence as in 3.4):

```mermaid
flowchart TB
  %% [系统名称] — 可在正文用 Markdown 小标题标注
  subgraph top[" "]
    direction LR
    A["[模块A]"]
    B["[模块B]"]
    C["[模块C]"]
  end
  subgraph mid[" "]
    direction LR
    A1["[子模块A1]"]
    B1["[子模块B1]"]
    C1["[子模块C1]"]
  end
  D["[模块D]"]
  E["[模块E]"]
  A --> B --> C
  A --> A1
  B --> B1
  C --> C1
  A1 --> D
  B1 --> D
  C1 --> D
  D --> E
```

### 3.3 模块功能说明

**Focus**: each module's **role** and the **relations between modules**. A patent does not
emphasize inputs and outputs.

- Role: what the module does within the overall solution.
- Relations: upstream and downstream dependencies, data and control flow, feedback loops.

### 3.4 系统流程说明

#### Flowchart

- Use a **fenced mermaid** block; **never** an ASCII text-and-arrow flowchart.
- Before final delivery, convert to PNG with the repository's
  **`scripts/disclosure/mermaid_render.py`** (local `mmdc`), which also generates Word
  **by default**. On failure, convert manually with **`md_to_docx.py`** as the terminal instructs.

#### Flow description

- Describe the steps briefly in prose, or map them onto the diagram's nodes. This **does not
  replace** the diagram.
- When the flow involves algorithms, scoring, constraints, or formal variables, put the
  symbol definitions and main formulas together in **3.4.1**, following
  **`disclosure_builder.md` §7.7**.

### 3.4.1 符号与公式

**Writing order**: **symbol and variable definitions** → **core formulas** (including
equation (1)) → prose explanation and the link back to the flow.

#### Symbol table example (usable directly in the body)

```markdown
#### （1）任务侧符号

| 符号 | 含义 | 下标/量纲 |
|------|------|-----------|
| \(i\) | 任务索引 | \(i=1,\ldots,N\) |
| \(b_{i,\mathrm{cpu}}\) | 任务 \(i\) 的 CPU 需求权重 | 无量纲，\(b_{i,\mathrm{cpu}}>0\) |
| \(b_{i,\mathrm{mem}}\) | 任务 \(i\) 的内存需求权重 | 同上 |

#### （2）节点侧符号

| 符号 | 含义 | 下标/量纲 |
|------|------|-----------|
| \(j\) | 计算节点索引 | \(j=1,\ldots,M\) |
| \(a_{j,\mathrm{cpu}}\) | 节点 \(j\) 的 CPU 资源饱和度 | 无量纲，\(a_{j,\mathrm{cpu}}\le 0\) 表示有余量 |
```

#### Formula do's and don'ts (mandatory conventions)

| Case | ✅ Recommended | ❌ Avoid |
|------|---------|---------|
| CPU-dimension weight | \(b_{i,\mathrm{cpu}}\) | \(b_i^{cpu}\) (a superscript reads as an exponent) |
| Node saturation | \(a_{j,\mathrm{cpu}} \le 0\) | \(a_j^{cpu} \le 0\) |
| Several dimensions side by side | \(b_{i,\mathrm{cpu}},\, b_{i,\mathrm{mem}}\) | \(b_i^{cpu}, b_i^{mem}\) |
| Display main formula | `\[ M_{ij} = \alpha b_{i,\mathrm{cpu}} + \beta a_{j,\mathrm{cpu}} \tag{1} \]` on one line | Stacking multiple `\\`-broken lines inside the block (renders unreliably) |
| Logical connectives | Write 「且 \(a_{j,\mathrm{mem}}\le 0\)」 outside the formula | `\text{且}` inside the formula |

**Inline vs display delimiters**: choose `\(...\)` / `\[...\]` **or** `$...$` / `$$...$$`
for the whole document, consistent with **`disclosure_builder.md` §7.7**.

### 3.5 关键技术参数

- Confidence and threshold values: meaning and range.
- Algorithm parameters: formulas and constraints.
- The parameter table must have a **「符号」column** that is **character-for-character
  identical to the 3.4.1 symbol table** (do not switch to `^{cpu}` in 3.5 when the body uses
  subscripts).
- Keep it consistent with the body's formulas and the embodiment values.

---

## Chapter 四: advantages over the prior art

Heading in the deliverable: `四、与现有技术相比，本发明具有哪些优点？`

- Give the summary argument first, then the detailed points.
- Echo the problems solved in chapter two and the protection points in chapter five.
- Technical detail lives in chapter three; this chapter is mainly argument.

---

## Chapter 五: key technical points and points to protect

Heading in the deliverable: `五、本发明的技术关键点和欲保护点是什么？`

- List the core innovations, each defined concisely.
- Refer to chapter three for the detailed solution (「具体实现见 3.4.1」).
- Avoid repeating long stretches of chapter three's technical detail.

---

## Chapter 六: other

Heading in the deliverable: `六、其它（实施例、技术效果、参数示例）`

### Embodiments

- Application scenario (de-identified).
- Known classes and unlabelled data scale (de-identified).
- A brief description of the system flow.
- **Technical effect**: quantitative or qualitative.
- **Example parameter settings**: annotate them as 「不作为权利要求限制」.

---

## De-identification checklist

| Check | How to de-identify |
|--------|----------|
| Business or industry name | Abstract to a generic description |
| Specific class labels | 分类A, 分类B, 分类C, and so on |
| Specific values | 「一定规模」, 「预设值」, and similar |
| Company or product name | Delete, or write 「某系统」 |

---

## What must never enter the delivered body

- **Never** add a **meta footer** anywhere in the document — least of all at the **end** —
  naming the skill repository, an example repository, `patent-disclosure-skill`, an
  `examples/` path, or text such as "teaching/fictional example" or "constitutes no legal or
  technical commitment". The deliverable is a formal technical disclosure and **ends with its
  substantive chapters**.

## Formula and parameter consistency checks

- Formula expression is uniform throughout (confidence weight, density adjustment coefficient, …).
- **Symbol conventions**: resource dimensions use subscripts such as `_{\mathrm{cpu}}`, with
  **no** `^{cpu}` or `^{mem}` superscript-dimension forms.
- **Symbol table complete**: 3.4.1 defines the symbols; every symbol in equation (1) and after
  appears in the table; **no** letter carries two meanings.
- **Formula correctness and logic**: no slips in any equation; inequality directions match the
  prose; formulas and the 3.4 flow / 3.3 modules are mutually derivable; boundary cases do not
  contradict.
- **Cross-section identity**: 3.4.1, the 3.5 「符号」column, the chapter six embodiments, and
  the body's formulas are **character-for-character consistent**.
- Threshold ranges consistent (0.5–1.5, 0.8–1.2).
- Parameter naming uniform (no synonymous-but-differently-named variants).
- LaTeX delimiters uniform throughout (`\(...\)`/`\[...\]` or `$`/`$$`, one pair chosen).
- Embodiment values correspond to section 3.5.
