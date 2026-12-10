# Standard Process for Graphics Debugging

Geometry, routing, placement, and format-conversion bugs (such as DSN-to-Circuit JSON coordinate mismatches) are much faster to diagnose when every pipeline stage emits structured 2D geometry instead of raw console logs.

tscircuit standardizes this workflow around [`debug`](https://www.npmjs.com/package/debug) and [`graphics-debug`](https://github.com/tscircuit/graphics-debug).

---

## 1. Instrument Pipeline Stages with `debug`

Create a `debug` logger whose namespace ends in `:graphics` (conventionally `tscircuit:<package>:graphics`) and guard any geometry-building work behind `debugGraphics.enabled` so normal runs incur zero overhead.

Always serialize each [`GraphicsObject`](https://github.com/tscircuit/graphics-debug#format) with `JSON.stringify(...)` so the `graphics-debug` log parser can extract the complete object from stderr without truncation:

```tsx
import Debug from "debug"
import type { GraphicsObject } from "graphics-debug"

const debugGraphics = Debug("tscircuit:dsn-converter:graphics")

export function convertDsnSessionToCircuitJson(dsnSession: DsnSession) {
  if (debugGraphics.enabled) {
    const stage1Graphics: GraphicsObject = {
      title: "Stage 1 DSN Input",
      coordinateSystem: "cartesian",
      points: dsnSession.pins.map((pin) => ({
        x: pin.x,
        y: pin.y,
        color: "crimson",
        label: pin.pinId,
      })),
      lines: dsnSession.wires.map((wire) => ({
        points: wire.routePoints,
        strokeColor: "royalblue",
        label: wire.netName,
      })),
      rects: dsnSession.components.map((component) => ({
        center: component.center,
        width: component.width,
        height: component.height,
        stroke: "dimgray",
        label: component.componentName,
      })),
    }
    debugGraphics(JSON.stringify({ graphics: stage1Graphics }))
  }

  const circuitElements = runDsnToCircuitJsonConversion(dsnSession)

  if (debugGraphics.enabled) {
    const stage2Graphics: GraphicsObject = {
      title: "Stage 2 Circuit JSON from DSN",
      coordinateSystem: "cartesian",
      points: extractPcbPortPoints(circuitElements),
      lines: extractPcbTraceLines(circuitElements),
      rects: extractPcbPadRects(circuitElements),
    }
    debugGraphics(JSON.stringify({ graphics: stage2Graphics }))
  }

  return circuitElements
}
```

### Supported `GraphicsObject` Primitives

| Field | Key Properties | Typical Use |
| :--- | :--- | :--- |
| `points` | `{ x, y, color?, label?, layer?, step? }` | Ports, pin anchors, vias, candidate nodes |
| `lines` | `{ points: { x, y }[], strokeColor?, strokeWidth?, strokeDash?, layer?, step?, label? }` | Routed traces, ratsnest segments, outlines |
| `rects` | `{ center: { x, y }, width, height, ccwRotationDegrees?, fill?, stroke?, layer?, step?, label? }` | Pads, component bodies, bounding boxes, keepouts |
| `circles` | `{ center: { x, y }, radius, fill?, stroke?, layer?, step?, label? }` | Plated/non-plated holes, clearance radii |
| `polygons` | `{ points: { x, y }[], fill?, stroke?, strokeWidth?, layer?, step?, label? }` | Copper pours, custom board or pad polygons |
| `arrows` | `{ start: { x, y }, end: { x, y }, doubleSided?, color?, label?, inlineLabel?, step? }` | Displacement vectors, edge directions, normals |
| `texts` | `{ x, y, text, anchorSide?, color?, fontSize?, rotation?, layer?, step? }` | Coordinate annotations, net names |

---

## 2. Capture Visualizations from `DEBUG=tscircuit:*graphics`

`debug` writes to **stderr** (`fd 2`), so redirect stderr to stdout (`2>&1` or `|&`) when piping into the `graphics-debug` CLI:

```bash
# Enable graphics logs across all tscircuit packages (or scope to one package)
export DEBUG="tscircuit:*graphics"

# 1. Write one SVG per stage (<slugified-title>-<index>.debug.svg)
bun test ./tests/dsn-roundtrip.test.ts 2>&1 | npx graphics-debug
# Wrote to "stage-1-dsn-input-1.debug.svg"
# Wrote to "stage-2-circuit-json-from-dsn-2.debug.svg"

# 2. Bundle every stage into a single scrollable HTML report
bun test ./tests/dsn-roundtrip.test.ts 2>&1 | npx graphics-debug --html
# Wrote to "graphicsdebug.debug.html"

# 3. Upload and print a shareable interactive viewer link (https://graphicsdebug.com)
bun test ./tests/dsn-roundtrip.test.ts 2>&1 | npx graphics-debug --url
```

> [!TIP]
> Do not commit temporary `*.debug.svg` or `graphicsdebug.debug.html` scratch outputs unless they belong to a dedicated fixture or snapshot directory.

---

## 3. Write Stage-by-Stage Markdown Reports (`stage1` / `stage2`)

When diagnosing multi-stage transforms (for example `stage1-dsn-input.md` -> `stage2-circuit-json-from-dsn.md`), pair each stage's **SVG visualization** with a **Markdown coordinate table** of all points, line endpoints, and bounding boxes. Seeing exact numeric coordinates alongside the rendered SVG immediately exposes unit-scale bugs (such as `um` vs `mm`), Y-axis flips, and half-pitch offsets.

```tsx
import { writeFileSync } from "node:fs"
import {
  type GraphicsObject,
  getSvgFromGraphicsObject,
  stackGraphicsHorizontally,
} from "graphics-debug"

export function writeStageDebugMarkdown(params: {
  filePath: string
  stageGraphics: GraphicsObject
}) {
  const { filePath, stageGraphics } = params
  const svgMarkup = getSvgFromGraphicsObject(stageGraphics)

  const pointRows = (stageGraphics.points ?? []).map(
    (point, index) =>
      `| ${index} | ${point.label ?? "-"} | ${point.x} | ${point.y} | ${point.layer ?? "-"} |`,
  )

  const rectRows = (stageGraphics.rects ?? []).map(
    (rect, index) =>
      `| ${index} | ${rect.label ?? "-"} | ${rect.center.x} | ${rect.center.y} | ${rect.width} | ${rect.height} |`,
  )

  const markdown = [
    `# ${stageGraphics.title ?? "Graphics Debug Stage"}`,
    "",
    "## Points",
    "",
    "| # | Label | X | Y | Layer |",
    "| --- | --- | --- | --- | --- |",
    ...pointRows,
    "",
    "## Boxes",
    "",
    "| # | Label | Center X | Center Y | Width | Height |",
    "| --- | --- | --- | --- | --- | --- |",
    ...rectRows,
    "",
    "## Visualization",
    "",
    svgMarkup,
    "",
  ].join("\n")

  writeFileSync(filePath, markdown, "utf8")
}
```

Following this pattern produces deterministic stage artifacts:

- `stage1-dsn-input.md` — raw parsed coordinates, wire polylines, and pad boxes in source units, plus inline SVG.
- `stage2-circuit-json-from-dsn.md` — converted `pcb_smtpad`, `pcb_port`, and `pcb_trace` geometry in Circuit JSON millimeters, plus inline SVG.

To compare two stages in a single frame, compose them with `stackGraphicsHorizontally` (or `mergeGraphics` when both stages share the same coordinate space):

```tsx
const comparisonGraphics = stackGraphicsHorizontally(
  [stage1Graphics, stage2Graphics],
  { titles: ["Stage 1: DSN Input", "Stage 2: Circuit JSON"] },
)
```

---

## 4. Solver `.visualize()` Convention & Snapshot Tests

Solver classes across tscircuit (`BaseSolver` subclasses in `@tscircuit/solver-utils`) expose a `visualize(): GraphicsObject` method returning the current state of points, lines, and obstacles (using `step` and `layer` fields when stepping through iterations in `<InteractiveGraphics>` from `graphics-debug/react`).

Once a geometry bug is reproduced and fixed, lock it in with `graphics-debug/matcher` in `bun:test`:

```tsx
import { expect, test } from "bun:test"
import "graphics-debug/matcher"

test("converted trace endpoints align with rotated pad centers", async () => {
  const solver = new MyRoutingSolver(reproInput)
  solver.solve()

  await expect(solver.visualize()).toMatchGraphicsSvg(import.meta.path)
})
```
