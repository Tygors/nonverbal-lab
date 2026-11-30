# Local development and preview

The workbench is a static build. **No service needs to stay running.** Start one only when you need it and stop it with `Ctrl-C` (or kill the PID on its port).

## Dev server

```bash
cd web
npm install        # first time only
npm run dev
# http://localhost:5173/
```

The Vite dev server reads the repository's `data/`, `media/` and `assets/` through a small middleware with HTTP Range support, so frame stepping and scrubbing work without a separate server.

## Build and preview the assembled site

```bash
cd web
npm run build:site          # Vite build + assemble ../dist
cd ..
python3 scripts/serve.py 8010 --root dist
# http://localhost:8010/
```

`scripts/serve.py` is a Range-enabled static server. Use it (not `python3 -m http.server`) when you need to scrub video. Stop it with `Ctrl-C`.

To stop a server that is running in the background:

```bash
lsof -ti tcp:5173 | xargs kill
lsof -ti tcp:8010 | xargs kill
```

## Checks

```bash
cd web
npm run typecheck
npm test
npm run build
```

Requirements: Node 24 or newer for the workbench. Blender 5.x, Python 3 and ffmpeg are only needed to re-render media; see the repository README.

## 中文

工作台是静态构建，**不需要任何服务常驻**；需要时再开，`Ctrl-C` 停掉。

```bash
# 开发（5173）
cd web && npm install && npm run dev

# 构建 + 预览组装后的站点（8010）
cd web && npm run build:site && cd ..
python3 scripts/serve.py 8010 --root dist
```

`scripts/serve.py` 支持 Range；如果要用逐帧/拖动，请用它而不是 `python3 -m http.server`。停止后台服务：

```bash
lsof -ti tcp:5173 | xargs kill
lsof -ti tcp:8010 | xargs kill
```

需要 Node 24+；Blender/ffmpeg 只在重渲媒体时需要。
