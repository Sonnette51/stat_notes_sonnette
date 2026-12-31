#!/usr/bin/env node
/**
 * Local Visual Management Server for Stat Hub (MkDocs Material + GitHub Pages)
 * Zero external npm dependencies — uses Node.js built-ins + repo's Python .venv.
 */

const http = require("http");
const fs = require("fs");
const path = require("path");
const { spawn, execFile } = require("child_process");

const PORT = Number(process.env.STAT_MANAGER_PORT || 3847);
const SITE_ROOT = path.resolve(__dirname, "..");
const DOCS_DIR = path.join(SITE_ROOT, "docs");
const PUBLIC_DIR = path.join(__dirname, "public");
const SOURCES_FILE = path.join(__dirname, "sources.json");
const VENV_PY = path.join(SITE_ROOT, ".venv", "bin", "python");
const PYTHON_BIN = fs.existsSync(VENV_PY) ? VENV_PY : "python3";
const VENV_MKDOCS = path.join(SITE_ROOT, ".venv", "bin", "mkdocs");
const MKDOCS_BIN = fs.existsSync(VENV_MKDOCS) ? VENV_MKDOCS : "mkdocs";

let previewProc = null;
let previewLogs = [];
const MAX_LOGS = 200;

function pushPreviewLog(line) {
  previewLogs.push(`[${new Date().toLocaleTimeString()}] ${line}`);
  if (previewLogs.length > MAX_LOGS) previewLogs.shift();
}

function sendJson(res, status, data) {
  const body = JSON.stringify(data);
  res.writeHead(status, {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "no-store",
  });
  res.end(body);
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    let total = 0;
    req.on("data", (c) => {
      total += c.length;
      if (total > 30 * 1024 * 1024) {
        reject(new Error("Payload too large"));
        req.destroy();
        return;
      }
      chunks.push(c);
    });
    req.on("end", () => resolve(Buffer.concat(chunks).toString("utf-8")));
    req.on("error", reject);
  });
}

function runProcess(cmd, args, options = {}) {
  return new Promise((resolve) => {
    const child = spawn(cmd, args, {
      cwd: options.cwd || SITE_ROOT,
      env: { ...process.env, PYTHONUNBUFFERED: "1" },
    });
    let stdout = "";
    let stderr = "";
    child.stdout.on("data", (d) => (stdout += d.toString("utf-8")));
    child.stderr.on("data", (d) => (stderr += d.toString("utf-8")));
    if (options.stdin != null) {
      child.stdin.write(options.stdin);
      child.stdin.end();
    }
    child.on("close", (code) => {
      resolve({ code, stdout, stderr });
    });
    child.on("error", (err) => {
      resolve({ code: -1, stdout, stderr: err.message });
    });
  });
}

function safeDocPath(relPath) {
  const cleaned = relPath.replace(/^\/+/, "");
  const full = path.resolve(DOCS_DIR, cleaned);
  if (!full.startsWith(DOCS_DIR + path.sep) && full !== DOCS_DIR) {
    throw new Error("Invalid path outside docs/");
  }
  return full;
}

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".gif": "image/gif",
  ".webp": "image/webp",
  ".svg": "image/svg+xml",
  ".pdf": "application/pdf",
  ".md": "text/markdown; charset=utf-8",
};

function serveStaticFile(res, filePath) {
  if (!fs.existsSync(filePath) || !fs.statSync(filePath).isFile()) {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Not found");
    return;
  }
  const ext = path.extname(filePath).toLowerCase();
  res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream" });
  fs.createReadStream(filePath).pipe(res);
}

async function handleApi(req, res, parsedUrl) {
  const pathname = parsedUrl.pathname;
  const method = req.method;

  try {
    // 1. Site overview: nav, files, stats
    if (pathname === "/api/site" && method === "GET") {
      const helper = await runProcess(PYTHON_BIN, [path.join(__dirname, "nav_helper.py"), "get"]);
      if (helper.code !== 0) {
        return sendJson(res, 500, { error: helper.stderr || "Failed to read mkdocs.yml" });
      }
      const data = JSON.parse(helper.stdout);
      // Count images
      let imageCount = 0;
      let pdfCount = 0;
      function walk(dir) {
        for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
          const full = path.join(dir, ent.name);
          if (ent.isDirectory()) walk(full);
          else {
            const ext = path.extname(ent.name).toLowerCase();
            if ([".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"].includes(ext)) imageCount++;
            if (ext === ".pdf") pdfCount++;
          }
        }
      }
      walk(DOCS_DIR);
      return sendJson(res, 200, {
        ...data,
        stats: {
          mdCount: data.files.length,
          imageCount,
          pdfCount,
          previewRunning: Boolean(previewProc),
          previewUrl: "http://127.0.0.1:8000",
        },
      });
    }

    // 2. Save nav
    if (pathname === "/api/nav" && method === "PUT") {
      const body = JSON.parse(await readBody(req));
      const helper = await runProcess(
        PYTHON_BIN,
        [path.join(__dirname, "nav_helper.py"), "set_nav"],
        { stdin: JSON.stringify({ nav: body.nav }) }
      );
      if (helper.code !== 0) {
        return sendJson(res, 500, { error: helper.stderr });
      }
      return sendJson(res, 200, { ok: true });
    }

    // 3. Read / Save / Create / Delete a Markdown file
    if (pathname === "/api/file" && method === "GET") {
      const rel = parsedUrl.searchParams.get("path") || "";
      const full = safeDocPath(rel);
      if (!fs.existsSync(full)) {
        return sendJson(res, 404, { error: "File not found" });
      }
      const content = fs.readFileSync(full, "utf-8");
      return sendJson(res, 200, { path: rel, content });
    }

    if (pathname === "/api/file" && method === "PUT") {
      const body = JSON.parse(await readBody(req));
      const full = safeDocPath(body.path);
      fs.mkdirSync(path.dirname(full), { recursive: true });
      fs.writeFileSync(full, body.content, "utf-8");
      return sendJson(res, 200, { ok: true, path: body.path });
    }

    if (pathname === "/api/file" && method === "DELETE") {
      const rel = parsedUrl.searchParams.get("path") || "";
      const full = safeDocPath(rel);
      if (fs.existsSync(full)) {
        fs.unlinkSync(full);
      }
      return sendJson(res, 200, { ok: true });
    }

    // 4. Transform Obsidian callouts / math formatting for current markdown
    if (pathname === "/api/transform" && method === "POST") {
      const body = JSON.parse(await readBody(req));
      const helper = await runProcess(
        PYTHON_BIN,
        [path.join(__dirname, "nav_helper.py"), "transform_md"],
        { stdin: JSON.stringify({ content: body.content }) }
      );
      if (helper.code !== 0) {
        return sendJson(res, 500, { error: helper.stderr });
      }
      return sendJson(res, 200, JSON.parse(helper.stdout));
    }

    // 5. Upload an image into course assets folder
    if (pathname === "/api/upload-image" && method === "POST") {
      const body = JSON.parse(await readBody(req));
      const { docPath, fileName, dataBase64 } = body;
      const docDir = path.dirname(docPath);
      const topCourse = docPath.split("/")[0] || "assets";
      const safeName = fileName.replace(/[^a-zA-Z0-9._\-\u4e00-\u9fa5]/g, "_");
      const stamp = Date.now().toString().slice(-6);
      const finalName = `${stamp}_${safeName}`;
      const assetRelFromDocs = path.posix.join(topCourse, "assets", "uploads", finalName);
      const full = safeDocPath(assetRelFromDocs);
      fs.mkdirSync(path.dirname(full), { recursive: true });
      const buf = Buffer.from(dataBase64.replace(/^data:[^;]+;base64,/, ""), "base64");
      fs.writeFileSync(full, buf);
      const relFromDoc = path.posix.relative(docDir === "." ? "" : docDir, assetRelFromDocs);
      return sendJson(res, 200, { ok: true, markdownPath: relFromDoc, docsPath: assetRelFromDocs });
    }

    // 6. Sources config & sync
    if (pathname === "/api/sources" && method === "GET") {
      let data = {
        lra: "/Users/sonnette/Desktop/线性回归分析",
        stat_inference: "/Users/sonnette/Desktop/统计推断讲义",
      };
      if (fs.existsSync(SOURCES_FILE)) {
        data = JSON.parse(fs.readFileSync(SOURCES_FILE, "utf-8"));
      }
      const status = {};
      for (const [k, v] of Object.entries(data)) {
        status[k] = { path: v, exists: fs.existsSync(v) };
      }
      return sendJson(res, 200, { sources: status });
    }

    if (pathname === "/api/sources" && method === "PUT") {
      const body = JSON.parse(await readBody(req));
      fs.writeFileSync(SOURCES_FILE, JSON.stringify(body.sources, null, 2), "utf-8");
      return sendJson(res, 200, { ok: true });
    }

    if (pathname === "/api/sync" && method === "POST") {
      const body = JSON.parse(await readBody(req) || "{}");
      const target = body.target || "all";
      const resSync = await runProcess(PYTHON_BIN, [
        path.join(SITE_ROOT, "scripts", "sync_notes.py"),
        target,
      ]);
      if (resSync.code !== 0) {
        return sendJson(res, 500, { error: resSync.stderr || resSync.stdout });
      }
      let parsed = [];
      try {
        parsed = JSON.parse(resSync.stdout);
      } catch {
        parsed = [{ raw: resSync.stdout }];
      }
      return sendJson(res, 200, { ok: true, results: parsed });
    }

    // 7. MkDocs local preview control & strict build check
    if (pathname === "/api/preview/status" && method === "GET") {
      return sendJson(res, 200, {
        running: Boolean(previewProc),
        url: "http://127.0.0.1:8000",
        logs: previewLogs.slice(-40),
      });
    }

    if (pathname === "/api/preview/start" && method === "POST") {
      if (!previewProc) {
        previewLogs = [];
        pushPreviewLog("正在启动 MkDocs 本地预览服务...");
        previewProc = spawn(MKDOCS_BIN, ["serve", "-a", "127.0.0.1:8000"], {
          cwd: SITE_ROOT,
        });
        previewProc.stdout.on("data", (d) =>
          d.toString("utf-8").split("\n").filter(Boolean).forEach(pushPreviewLog)
        );
        previewProc.stderr.on("data", (d) =>
          d.toString("utf-8").split("\n").filter(Boolean).forEach(pushPreviewLog)
        );
        previewProc.on("close", (code) => {
          pushPreviewLog(`预览服务已退出 (code=${code})`);
          previewProc = null;
        });
      }
      return sendJson(res, 200, { ok: true, url: "http://127.0.0.1:8000" });
    }

    if (pathname === "/api/preview/stop" && method === "POST") {
      if (previewProc) {
        previewProc.kill("SIGTERM");
        previewProc = null;
        pushPreviewLog("已停止本地预览服务。");
      }
      return sendJson(res, 200, { ok: true });
    }

    if (pathname === "/api/build" && method === "POST") {
      const buildRes = await runProcess(MKDOCS_BIN, ["build", "--clean"]);
      return sendJson(res, buildRes.code === 0 ? 200 : 500, {
        ok: buildRes.code === 0,
        stdout: buildRes.stdout,
        stderr: buildRes.stderr,
      });
    }

    // 8. Git status, log, and deploy
    if (pathname === "/api/git/status" && method === "GET") {
      const st = await runProcess("git", ["status", "--porcelain"]);
      const log = await runProcess("git", [
        "log",
        "-n",
        "12",
        "--pretty=format:%h|%ad|%s",
        "--date=format:%Y-%m-%d %H:%M",
      ]);
      const branch = await runProcess("git", ["rev-parse", "--abbrev-ref", "HEAD"]);
      const files = st.stdout
        .split("\n")
        .filter(Boolean)
        .map((line) => ({
          status: line.slice(0, 2).trim(),
          file: line.slice(3).replace(/^"|"$/g, ""),
        }));
      const commits = log.stdout
        .split("\n")
        .filter(Boolean)
        .map((line) => {
          const [hash, date, ...msg] = line.split("|");
          return { hash, date, message: msg.join("|") };
        });
      return sendJson(res, 200, {
        branch: branch.stdout.trim(),
        changes: files,
        commits,
      });
    }

    if (pathname === "/api/git/deploy" && method === "POST") {
      const body = JSON.parse(await readBody(req) || "{}");
      const message = (body.message || "Update course notes via Stat Hub Manager").trim();
      const runBuild = Boolean(body.runBuild);
      const steps = [];

      if (runBuild) {
        const b = await runProcess(MKDOCS_BIN, ["build", "--clean"]);
        steps.push({ step: "mkdocs build", ok: b.code === 0, output: (b.stdout + "\n" + b.stderr).trim() });
        if (b.code !== 0) {
          return sendJson(res, 400, { ok: false, error: "MkDocs 构建检查未通过，已中止推送", steps });
        }
      }

      const add = await runProcess("git", ["add", "-A"]);
      steps.push({ step: "git add -A", ok: add.code === 0, output: add.stderr || "已暂存所有更改" });

      const st = await runProcess("git", ["status", "--porcelain"]);
      if (st.stdout.trim()) {
        const commit = await runProcess("git", ["commit", "-m", message]);
        steps.push({ step: "git commit", ok: commit.code === 0, output: (commit.stdout + "\n" + commit.stderr).trim() });
        if (commit.code !== 0) {
          return sendJson(res, 500, { ok: false, error: "Git 提交失败", steps });
        }
      } else {
        steps.push({ step: "git commit", ok: true, output: "工作区无新变更，跳过提交" });
      }

      const push = await runProcess("git", ["push", "origin", "main"]);
      steps.push({ step: "git push origin main", ok: push.code === 0, output: (push.stdout + "\n" + push.stderr).trim() });
      if (push.code !== 0) {
        return sendJson(res, 500, { ok: false, error: "推送 GitHub 失败，请检查网络或 SSH 权限", steps });
      }

      return sendJson(res, 200, { ok: true, steps });
    }

    return sendJson(res, 404, { error: "API route not found" });
  } catch (err) {
    return sendJson(res, 500, { error: err.message });
  }
}

const server = http.createServer((req, res) => {
  const parsedUrl = new URL(req.url, `http://127.0.0.1:${PORT}`);
  const pathname = decodeURIComponent(parsedUrl.pathname);

  if (pathname.startsWith("/api/")) {
    return handleApi(req, res, parsedUrl);
  }

  // Serve docs assets directly for live editor preview
  if (pathname.startsWith("/docs-static/")) {
    const rel = pathname.slice("/docs-static/".length);
    try {
      const full = safeDocPath(rel);
      return serveStaticFile(res, full);
    } catch {
      res.writeHead(403);
      res.end("Forbidden");
      return;
    }
  }

  const target = pathname === "/" ? path.join(PUBLIC_DIR, "index.html") : path.join(PUBLIC_DIR, pathname);
  serveStaticFile(res, target);
});

process.on("SIGINT", () => {
  if (previewProc) previewProc.kill("SIGTERM");
  process.exit(0);
});
process.on("SIGTERM", () => {
  if (previewProc) previewProc.kill("SIGTERM");
  process.exit(0);
});

server.listen(PORT, "127.0.0.1", () => {
  console.log(`\n  Stat Hub 本地笔记管理台已启动: http://127.0.0.1:${PORT}\n`);
});
