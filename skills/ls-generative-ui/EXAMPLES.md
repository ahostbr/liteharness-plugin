# Widgets: worked examples

## Worked examples

### 1. Confirm action (prompt_widget catalog)

```json
{
  "type": "catalog",
  "component": "genui.Button",
  "props": { "label": "Ship it", "variant": "primary" },
  "title": "Deploy confirmation",
  "requestId": "widget-btn-7f3a9e2c",
  "agentId": "{your-id}"
}
```

### 2. Pick from a list (prompt_widget catalog form)

```json
{
  "type": "catalog",
  "component": "genui.FormField",
  "props": {
    "name": "model",
    "label": "Pick a model",
    "type": "select",
    "options": [
      { "label": "Opus", "value": "opus" },
      { "label": "Sonnet", "value": "sonnet" },
      { "label": "Haiku", "value": "haiku" }
    ]
  },
  "title": "Model selection",
  "requestId": "widget-pick-a1b2c3d4",
  "agentId": "{your-id}"
}
```

### 3. Display a chart (render_widget html)

```json
{
  "type": "html",
  "title": "Weekly Signups",
  "content": "<canvas id='c' style='max-height:380px'></canvas><script>new Chart(document.getElementById('c'),{type:'bar',data:{labels:['Mon','Tue','Wed','Thu','Fri'],datasets:[{label:'Signups',data:[42,58,35,71,90],backgroundColor:'#d4a853'}]},options:{responsive:true,plugins:{legend:{labels:{color:'#e8e0d4'}}},scales:{x:{ticks:{color:'#94a3b8'}},y:{ticks:{color:'#94a3b8'}}}}})</script>"
}
```

### 4. Custom interactive HTML (prompt_widget html)

```json
{
  "type": "html",
  "content": "<button id='b' style='padding:10px 20px;background:#7c3aed;color:white;border:0;border-radius:6px;cursor:pointer'>Click me</button><script>document.getElementById('b').addEventListener('click',function(){window.parent.postMessage({type:'widget-response',action:'click',data:{x:42}},'*');});</script>",
  "title": "Custom HTML widget",
  "requestId": "widget-html-9e2c7f3a",
  "agentId": "{your-id}"
}
```

### 5. Dashboard layout (render_widget specs)

```json
{
  "type": "specs",
  "title": "System Health",
  "specs": [
    {
      "component": "genui.Grid",
      "props": { "columns": 2 },
      "children": [
        {
          "component": "genui.StatCard",
          "props": { "title": "CPU", "value": "34%", "trend": "-2%" }
        },
        {
          "component": "genui.StatCard",
          "props": { "title": "Memory", "value": "6.1 GB", "trend": "+0.4 GB" }
        }
      ]
    },
    {
      "component": "genui.ToolCard",
      "props": { "name": "Redis", "description": "Cache layer", "status": "healthy" }
    }
  ]
}
```
