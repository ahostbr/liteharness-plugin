---
name: ls-generative-ui
description: Widgets inside LiteSuite's Frontier or Orchestrator chat. Not in a terminal seat - use Theater there.
---

# Widgets in the chat

Only for agents that answer inside **Frontier Chat** or **Orchestrator Chat**. A terminal seat (`LITESUITE_LEAF_ID` is set) is refused; it shows things with `ls-theater` and asks short questions in its reply.

| Tool | Does |
| --- | --- |
| `render_widget` | shows something and returns at once |
| `prompt_widget` | shows something and waits for the user's answer |

Both take `type` and `title`. `prompt_widget` also needs `requestId` (new for every call, `widget-` and 8 random hex digits) and `agentId` (your registered id; never invent one), and takes `timeout` in milliseconds. It returns `{requestId, action: "click"|"submit"|"dismiss", data, timestamp}` for the first answer; ask again for a second step.

## Three types, in this order

1. **`catalog`**: one finished component, `component` and `props`.
2. **`specs`**: several of them in a layout, `specs: [{component, props, children}]`.
3. **`html`**: only when the first two can't show it. `content` is a snippet without html, head or body tags. `Chart` (Chart.js 4) and `d3` (7) are there; other scripts from an https address. No fetch, no access to the page around it. To answer a `prompt_widget`:

```js
window.parent.postMessage({ type: "widget-response", action: "click", data: { x: 42 } }, "*");
```

## Components

| Component | Props |
| --- | --- |
| `genui.Button` | `label, variant` · answers `click` |
| `genui.FormField` | `name, type, label, placeholder?, options?` · type `text textarea number select checkbox radio` · answers `submit` with `data.fields` |
| `genui.Select` | `options: [{label, value}], value` · answers like a form |
| `genui.StatCard` | `title, value, trend?, icon?` |
| `genui.MetricRow` | `metrics: [{label, value}]` |
| `genui.DataTable` | `columns: [..], rows: [[..]]` |
| `genui.ProgressRing` | `value, max, label?` |
| `genui.TLDR` · `genui.KeyTakeaways` | `text` · `items: [..]` |
| `genui.ExecutiveSummary` | `title, sections: [{heading, body}]` |
| `genui.StepCard` | `step, title, description` |
| `genui.CodeBlock` | `code, language` |
| `genui.CalloutCard` | `type: info warning error success, title, message` |
| `genui.LinkCard` · `genui.ToolCard` · `genui.BookCard` | `url, title, description?` · `name, description, status?` · `title, author, description?` |
| `genui.StatusIndicator` · `genui.CategoryBadge` | `status: online offline warning, label` · `category, color` |
| `genui.Section` · `genui.Grid` | `title, children` · `columns, children` |
| `genui.Tabs` · `genui.Accordion` | `tabs: [{label, content}]` · `items: [{title, content}]` |

```json
{ "type": "catalog", "component": "genui.Button", "props": { "label": "Ship it", "variant": "primary" },
  "title": "Deploy", "requestId": "widget-7f3a9e2c", "agentId": "<your id>" }
```

One clear widget beats five. Five worked examples are in `EXAMPLES.md` beside this file; for a Codex agent in Frontier there is `codex-generative-ui.md`.
