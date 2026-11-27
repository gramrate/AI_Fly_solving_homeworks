// Pure text and navigation rules shared by the browser and Node's test runner.
function languageName(value) {
  const aliases = {
    py: "python",
    python: "python",
    js: "javascript",
    javascript: "javascript",
    json: "json",
    sh: "bash",
    shell: "bash",
    bash: "bash",
    text: "text",
    plaintext: "text",
  };
  return aliases[String(value).trim().toLowerCase()] || "text";
}
function messageParts(value) {
  const text = String(value || "");
  const parts = [];
  const opening = /^ {0,3}(`{3,}|~{3,})([^\n]*)\r?\n/gm;
  let cursor = 0,
    match;
  while ((match = opening.exec(text))) {
    if (match.index > cursor)
      parts.push({ type: "text", text: text.slice(cursor, match.index) });
    const start = opening.lastIndex;
    const closing = new RegExp(
      "^ {0,3}" + match[1][0] + "{" + match[1].length + ",}[ \\t]*\\r?$",
      "gm",
    );
    closing.lastIndex = start;
    const end = closing.exec(text);
    parts.push({
      type: "code",
      language: languageName(match[2]),
      text: text.slice(start, end ? end.index : text.length),
    });
    cursor = end ? closing.lastIndex : text.length;
    opening.lastIndex = cursor;
    if (!end) break;
  }
  if (cursor < text.length)
    parts.push({ type: "text", text: text.slice(cursor) });
  return parts;
}
function codeFence(code, language) {
  const longest = Math.max(
    0,
    ...(code.match(/`+/g) || []).map((s) => s.length),
  );
  const fence = "`".repeat(Math.max(3, longest + 1));
  return (
    fence +
    languageName(language) +
    "\n" +
    code +
    (code.endsWith("\n") ? "" : "\n") +
    fence
  );
}
function codeTokens(code, language) {
  if (language === "text") return [{ text: code, kind: "" }];
  const pattern =
    /("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|#[^\n]*|\/\/[^\n]*|\b(?:def|class|return|if|else|elif|for|while|in|import|from|as|with|try|except|raise|pass|True|False|None|const|let|var|function|async|await|new|throw|true|false|null|export)\b|\b\d+(?:\.\d+)?\b)/g;
  const result = [];
  let cursor = 0,
    match;
  while ((match = pattern.exec(code))) {
    if (match.index > cursor)
      result.push({ text: code.slice(cursor, match.index), kind: "" });
    const token = match[0];
    result.push({
      text: token,
      kind: /^["']/.test(token)
        ? "string"
        : /^(#|\/\/)/.test(token)
          ? "comment"
          : /^\d/.test(token)
            ? "number"
            : "keyword",
    });
    cursor = pattern.lastIndex;
  }
  if (cursor < code.length) result.push({ text: code.slice(cursor), kind: "" });
  return result;
}
function formatCode(code, language) {
  return language === "json" ? JSON.stringify(JSON.parse(code), null, 2) : code;
}
const viewTabs = {
  chat: [],
  skills: ["catalog", "updates"],
  evaluations: [],
  activity: ["usage", "events", "doctor"],
  settings: ["general", "mcp"],
};
function routeFromURL(value) {
  const params = new URL(value, "http://local/").searchParams;
  const view = Object.hasOwn(viewTabs, params.get("view"))
    ? params.get("view")
    : "chat";
  const tabs = viewTabs[view];
  return {
    session: params.get("session"),
    view,
    tab: tabs.includes(params.get("tab")) ? params.get("tab") : tabs[0] || "",
  };
}
function routeURL({ session, view, tab }) {
  const params = new URLSearchParams();
  if (session) params.set("session", session);
  params.set("view", view);
  if (tab) params.set("tab", tab);
  return "?" + params.toString();
}
class CodeWindow {
  constructor() {
    this.draft = { code: "", language: "python" };
    this.current = { ...this.draft, readOnly: false };
  }
  open(readOnly, code = "", language = "text") {
    this.current = readOnly
      ? { code, language, readOnly: true }
      : { ...this.draft, readOnly: false };
    return this.current;
  }
  updateDraft(code, language) {
    this.draft = { code, language };
    if (!this.current.readOnly)
      this.current = { ...this.draft, readOnly: false };
  }
  clearDraft() {
    this.updateDraft("", this.draft.language);
  }
}
function transcriptPosition({ top, height, total }, force) {
  return { follow: force || total - height - top < 64, top };
}
function toolActivity(events, runId, run) {
  const calls = new Map();
  for (const event of events || []) {
    if (event.run_id !== runId) continue;
    const data = event.data;
    if (event.type === "tool_call")
      calls.set(data.id, {
        id: data.id,
        runId,
        name: data.name,
        arguments: data.arguments || {},
        status: "running",
        result: null,
      });
    if (event.type === "tool_result" && calls.has(data.id))
      Object.assign(calls.get(data.id), {
        status: data.ok
          ? "done"
          : data.status === "done"
            ? "error"
            : data.status,
        result: data.result,
      });
  }
  if (run?.run_id === runId)
    for (const call of calls.values()) {
      const current = run.calls?.[call.id];
      if (call.result === null && current) call.status = current.status;
    }
  return [...calls.values()];
}
if (typeof module !== "undefined")
  module.exports = {
    toolActivity,
    CodeWindow,
    transcriptPosition,
    messageParts,
    codeFence,
    codeTokens,
    formatCode,
    routeFromURL,
    routeURL,
  };

if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const labels = {
    done: "завершён",
    running: "выполняется",
    failed: "ошибка",
    budget_exhausted: "исчерпан лимит",
    awaiting_confirmation: "ждёт подтверждения",
    awaiting_plan_approval: "ждёт утверждения плана",
    awaiting_resolution: "нужно решение после сбоя",
    plan_rejected: "план отклонён",
    complete: "полные данные",
    partial: "неполные данные",
    unknown: "нет данных",
  };
  let settingsLoaded = false,
    lastSnapshot = "",
    decision = {};
  let sid = new URLSearchParams(location.search).get("session"),
    working = false,
    forceFollow = true;
  const codeWindow = new CodeWindow();
  async function api(path, body) {
    const response = await fetch(
      path,
      body
        ? {
            method: "POST",
            headers: { "Content-Type": "application/json", "X-Workbench": "1" },
            body: JSON.stringify(body),
          }
        : {},
    );
    const data = await response.json();
    if (!response.ok) throw Error(data.error);
    return data;
  }
  function node(tag, text) {
    const el = document.createElement(tag);
    el.textContent = text;
    return el;
  }
  async function action(action, extra = {}) {
    try {
      await api("/api/action", { action, session_id: sid, ...extra });
      await refresh();
      return true;
    } catch (e) {
      $("error").textContent = e.message;
      return false;
    }
  }
  $("new").onclick = async () => {
    try {
      const s = await api("/api/action", { action: "create" });
      setRoute({ session: s.session_id, view: "chat", tab: "" });
      await refresh();
    } catch (e) {
      $("error").textContent = e.message;
    }
  };
  $("composer").onsubmit = async (e) => {
    e.preventDefault();
    if (working || submitting || !$("prompt").value.trim()) return;
    submitting = true;
    $("send").disabled = true;
    const text = $("prompt").value;
    try {
      if (!sid) {
        const session = await api("/api/action", { action: "create" });
        setRoute({ session: session.session_id, view: "chat", tab: "" });
        $("prompt").value = text;
      }
      forceFollow = true;
      const ok = await action("message", { text, model: $("model").value });
      if (ok && $("prompt").value === text) {
        $("prompt").value = "";
        saveDraft();
      }
    } catch (error) {
      $("error").textContent = error.message;
    } finally {
      submitting = false;
      $("send").disabled = working;
    }
  };
  function filterSkills() {
    const query = $("skill-search").value.toLowerCase();
    for (const row of $("skills").children)
      row.hidden = !row.textContent.toLowerCase().includes(query);
  }
  $("skill-search").oninput = filterSkills;
  $("market-check").onclick = () => action("market-check");
  $("eval").onclick = () => action("eval");
  $("settings").onsubmit = async (e) => {
    e.preventDefault();
    let servers;
    try {
      servers = JSON.parse($("mcp-config").value || "{}");
    } catch {
      setRoute({ session: sid, view: "settings", tab: "mcp" });
      $("settings-error").textContent =
        "Некорректный JSON. Проверьте кавычки и скобки.";
      $("mcp-config").focus();
      return;
    }
    $("settings-error").textContent = "";
    $("save-settings").disabled = true;
    const ok = await action("settings", {
      model: $("settings-model").value,
      source: $("source").value,
      mode: $("execution-mode").value,
      market_enabled: $("market-enabled").checked,
      auto_update: $("auto-update").checked,
      mcp_servers: servers,
      disabled_skills: $("disabled-skills")
        .value.split(",")
        .map((s) => s.trim())
        .filter(Boolean),
    });
    $("save-settings").disabled = false;
    if (ok) {
      settingsDirty = false;
      $("settings-feedback").textContent = "Настройки сохранены";
      notify("Настройки сохранены");
    }
  };
  $("resume").onclick = () => action("resume", decision);
  $("approve").onclick = () => action("approve", decision);
  $("deny").onclick = () => action("deny", decision);
  async function refresh() {
    try {
      const requestedSid = sid;
      const data = await api(
        "/api/state" + (sid ? "?session=" + encodeURIComponent(sid) : ""),
      );
      if (requestedSid !== sid) return;
      const snapshot = JSON.stringify(data);
      if (snapshot === lastSnapshot) return;
      lastSnapshot = snapshot;
      const transcript = $("chat-scroll");
      const position = transcriptPosition(
        {
          top: transcript.scrollTop,
          height: transcript.clientHeight,
          total: transcript.scrollHeight,
        },
        forceFollow,
      );
      const previousContent = $("messages").dataset.key;
      const previousPending = $("pending").textContent;
      working = data.busy;
      for (const id of ["approve", "deny", "eval", "market-check"])
        $(id).disabled = working;
      $("resume").hidden = working || data.run?.status !== "running";
      $("error").textContent = data.error || "";
      $("status").textContent = working
        ? "Агент выполняет задачу…"
        : data.run
          ? `Запуск: ${labels[data.run.status] || data.run.status}`
          : sid
            ? "Готов к новой задаче"
            : "Новый диалог";
      $("send").disabled = working || submitting;
      $("sessions").replaceChildren(
        ...data.sessions.map((s) => {
          const a = node("a", "");
          a.append(node("span", s.title));
          a.href = routeURL({ session: s.session_id, view: "chat", tab: "" });
          a.title = s.title;
          if (s.session_id === sid) a.setAttribute("aria-current", "page");
          return a;
        }),
      );
      if (!$("model").options.length) {
        for (const m of data.models) {
          const o = node("option", `${m.id} · ×${m.coefficient}`);
          o.value = m.id;
          $("model").append(o);
        }
        $("model").value = data.model;
        $("settings-model").replaceChildren(
          ...[...$("model").options].map((o) => o.cloneNode(true)),
        );
        $("settings-model").value = data.model;
      }
      if (!settingsLoaded) {
        $("execution-mode").value = data.settings.mode || "auto";
        $("source").value = (data.settings.market.source || "").endsWith("v2")
          ? "v2"
          : "v1";
        $("market-enabled").checked = !!data.settings.market.enabled;
        $("auto-update").checked = !!data.settings.market.auto_update;
        $("mcp-config").value = JSON.stringify(
          data.settings.mcp_servers,
          null,
          2,
        );
        $("disabled-skills").value = data.disabled_skills.join(", ");
        settingsLoaded = true;
      }
      $("provider").textContent =
        "Провайдер: " +
        data.provider +
        " · ключ хранится в локальном config.yaml";
      $("market-error").textContent = data.market_error || "";
      $("mcp").textContent = JSON.stringify(
        {
          servers: data.settings.mcp_servers,
          last_discovery:
            [...(data.events || [])]
              .reverse()
              .find((e) => e.type === "mcp_discovered")?.data ||
            "Подключение проверяется при запуске задачи",
        },
        null,
        2,
      );
      $("skills").replaceChildren(
        ...[
          ...data.market,
          ...Object.values(data.skills)
            .filter((s) => !data.market.some((m) => m.name === s.name))
            .map((s) => ({
              ...s,
              installed: { version: "локальная" },
              rollback_available: false,
            })),
        ].map((skill) => {
          const row = node("div", "");
          row.className = "skill";
          row.append(
            node("strong", skill.name),
            node("p", skill.description || ""),
            node(
              "p",
              skill.installed
                ? "Установлена версия " +
                    skill.installed.version +
                    (skill.update_available ? " · доступно обновление" : "")
                : "Не установлен",
            ),
          );
          const b = node(
            "button",
            skill.installed ? "Откатить версию" : "Установить",
          );
          b.disabled =
            working || (!!skill.installed && !skill.rollback_available);
          b.onclick = () =>
            action(skill.installed ? "rollback" : "install", {
              name: skill.name,
            });
          row.append(b);
          return row;
        }),
      );
      filterSkills();
      $("updates").replaceChildren(
        node(
          "p",
          data.market_check
            ? `Последняя проверка: ${new Date(data.market_check.time).toLocaleString("ru")}. Новые скиллы: ${data.market_check.new.join(", ") || "нет"}. Обновления: ${data.market_check.updates.join(", ") || "нет"}. ${data.market_check.errors.join("; ")}`
            : "Маркет ещё не проверялся.",
        ),
        ...(data.candidates || []).map((c) =>
          node(
            "p",
            `Кандидат: ${c.name}, версия ${c.version}. Решение и результаты проверки показаны ниже, если сравнение завершено.`,
          ),
        ),
        ...data.updates.map((update) =>
          node("pre", JSON.stringify(update, null, 2)),
        ),
      );
      $("eval-progress").textContent = (data.evaluation_progress || [])
        .map((p) => `${p.name}: ${p.completed} из ${p.total} попыток`)
        .join(" · ");
      $("evaluations").replaceChildren(
        ...data.evaluations.map((r) => {
          const d = node("details", "");
          const a = node("a", "Открыть отчёт");
          a.href = r.url;
          const rows = r.trials || [];
          d.append(
            node("summary", r.name),
            node(
              "p",
              `${rows.filter((t) => t.outcome_pass).length} успешных из ${rows.length}. Все попытки включены.`,
            ),
            a,
          );
          const wrap = node("div", "");
          wrap.className = "table-scroll";
          const table = node("table", "");
          table.append(node("caption", "Результаты отдельных попыток"));
          const heading = node("tr", "");
          for (const title of [
            "Сценарий",
            "Версия",
            "Результат",
            "Токены",
            "События",
          ]) {
            const th = node("th", title);
            th.scope = "col";
            heading.append(th);
          }
          const head = node("thead", "");
          head.append(heading);
          table.append(head);
          const body = node("tbody", "");
          for (const t of r.trials || []) {
            const row = node("tr", "");
            for (const value of [
              t.case_id,
              `${t.variant}${t.trial}`,
              t.outcome_pass ? "успех" : "неуспех",
              t.total_tokens === null
                ? "нет данных"
                : `${t.total_tokens}${t.usage_completeness === "complete" ? "" : " (частично)"}`,
            ])
              row.append(node("td", value));
            const link = node("a", "Журнал");
            link.setAttribute(
              "aria-label",
              `Журнал ${t.case_id} ${t.variant}${t.trial}`,
            );
            link.href = r.url.replace(/summary\.md$/, "") + t.events_path;
            const cell = node("td", "");
            cell.append(link);
            row.append(cell);
            body.append(row);
          }
          table.append(body);
          wrap.append(table);
          d.append(wrap);
          const explanation = node("details", "");
          explanation.append(
            node("summary", "Полный текст отчёта и выводы"),
            node("pre", r.summary),
          );
          d.append(explanation);
          return d;
        }),
      );
      if (data.run) {
        decision = {
          run_id: data.run.run_id,
          call_id:
            data.run.status === "awaiting_plan_approval"
              ? "plan"
              : Object.values(data.run.calls).find(
                  (c) => c.status === "awaiting_confirmation",
                )?.id,
        };
        const dialogue =
          data.dialogue ||
          data.run.messages.filter(
            (m) => m.role === "user" || (m.role === "assistant" && m.content),
          );
        const activity = new Map(
          dialogue
            .filter((m) => m.role === "user" && m.run_id)
            .map((m) => [
              m.run_id,
              toolActivity(data.events, m.run_id, data.run),
            ]),
        );
        const dialogueKey = JSON.stringify([dialogue, [...activity.values()]]);
        if ($("messages").dataset.key !== dialogueKey) {
          const open = new Set(
            [...$("messages").querySelectorAll("details[open]")].map(
              (d) => d.id,
            ),
          );
          $("messages").dataset.key = dialogueKey;
          const elements = [];
          for (const m of dialogue) {
            const el = node("div", "");
            el.className = "message " + m.role;
            el.append(
              Object.assign(node("div", m.role === "user" ? "Вы" : "Агент"), {
                className: "message-author",
              }),
              renderMessage(m.content),
            );
            elements.push(el);
            if (m.role === "user")
              for (const step of activity.get(m.run_id) || [])
                elements.push(renderToolStep(step, open));
          }
          $("messages").replaceChildren(...elements);
        }
        const waiting = [
          "awaiting_confirmation",
          "awaiting_plan_approval",
        ].includes(data.run.status);
        $("confirmation").hidden = !waiting;
        $("pending").textContent = waiting
          ? JSON.stringify(
              data.run.status === "awaiting_plan_approval"
                ? data.run.plan
                : Object.values(data.run.calls)
                    .filter((c) => c.status === "awaiting_confirmation")
                    .map((c) => ({ tool: c.name, arguments: c.args })),
              null,
              2,
            )
          : "";
      }
      if (!data.run) {
        $("messages").dataset.key = "";
        $("messages").replaceChildren(emptyChat());
        $("confirmation").hidden = true;
        $("pending").textContent = "";
      }
      if (
        previousContent !== $("messages").dataset.key ||
        previousPending !== $("pending").textContent
      ) {
        requestAnimationFrame(() => {
          if (requestedSid !== sid) return;
          if (currentRoute.view === "chat") {
            transcript.scrollTop = position.follow
              ? transcript.scrollHeight
              : position.top;
            $("new-replies").hidden = position.follow;
          } else $("new-replies").hidden = false;
          forceFollow = false;
        });
      }
      $("stats").replaceChildren();
      if (!data.stats) {
        $("stats").append(node("dt", "Начните диалог, чтобы увидеть расход."));
        $("chat-usage").textContent = "Расход сессии";
      }
      if (data.run_stats) {
        for (const [key, label] of [
          ["input_tokens", "Запуск: входные"],
          ["output_tokens", "Запуск: выходные"],
          ["total_tokens", "Запуск: всего"],
        ]) {
          $("stats").append(
            node("dt", label),
            node(
              "dd",
              data.run_stats[key] === null
                ? "Нет данных"
                : new Intl.NumberFormat("ru").format(data.run_stats[key]),
            ),
          );
        }
      }
      if (data.stats) {
        $("chat-usage").textContent =
          (data.stats.total_tokens === null
            ? "Нет данных"
            : new Intl.NumberFormat("ru").format(data.stats.total_tokens) +
              " токенов") +
          (data.stats.usage_completeness === "complete"
            ? " за сессию"
            : " · неполный учёт");
        for (const [key, label] of [
          ["input_tokens", "Входные"],
          ["output_tokens", "Выходные"],
          ["total_tokens", "Всего"],
          ["usage_completeness", "Полнота учёта"],
        ]) {
          $("stats").append(
            node("dt", label),
            node(
              "dd",
              data.stats[key] === null
                ? "Нет данных"
                : typeof data.stats[key] === "number"
                  ? new Intl.NumberFormat("ru").format(data.stats[key])
                  : labels[data.stats[key]] || data.stats[key],
            ),
          );
        }
      }
      $("calls").textContent = data.stats
        ? JSON.stringify(
            {
              tools: data.stats.tools,
              skills: data.stats.skills,
              mcp: data.stats.mcp_calls,
            },
            null,
            2,
          )
        : "Пока нет вызовов";
      $("events").replaceChildren(
        ...(data.events || [])
          .slice()
          .reverse()
          .map((e) => {
            const d = node("details", "");
            d.id = "event-" + e.id;
            d.append(
              node("summary", e.type),
              node("pre", JSON.stringify(e.data, null, 2)),
            );
            return d;
          }),
      );
      $("doctor").replaceChildren(
        node("p", data.doctor?.limitations || "Откройте сессию для анализа."),
        ...(data.doctor?.findings || []).map((f) => {
          const p = node("p", `${f.interpretation} ${f.suggestion} `);
          for (const id of f.event_ids) {
            const link = node("a", "Событие " + id.slice(0, 6));
            link.href =
              routeURL({ session: sid, view: "activity", tab: "events" }) +
              "#event-" +
              id;
            link.onclick = (e) => {
              e.preventDefault();
              setRoute({ session: sid, view: "activity", tab: "events" });
              const target = $("event-" + id);
              if (target) {
                target.open = true;
                target.scrollIntoView({ block: "center" });
              }
            };
            p.append(link, document.createTextNode(" "));
          }
          return p;
        }),
      );
    } catch (e) {
      $("error").textContent = e.message;
    }
  }
  let currentRoute = routeFromURL(location.href),
    settingsDirty = false,
    submitting = false;
  let codeOpener = null;
  const viewTitles = {
    chat: "Чат",
    skills: "Скиллы",
    evaluations: "Проверки",
    activity: "Активность",
    settings: "Настройки",
  };
  function notify(message) {
    $("toast").textContent = message;
    clearTimeout(notify.timer);
    notify.timer = setTimeout(() => ($("toast").textContent = ""), 3500);
  }
  function saveDraft() {
    sessionStorage.setItem("draft:" + (sid || "new"), $("prompt").value);
  }
  function loadDraft() {
    $("prompt").value = sessionStorage.getItem("draft:" + (sid || "new")) || "";
  }
  function setRoute(route, push = true) {
    const previous = sid;
    if (previous !== route.session) saveDraft();
    currentRoute = route;
    sid = route.session;
    if (previous !== sid) {
      lastSnapshot = "";
      forceFollow = true;
      $("new-replies").hidden = true;
      loadDraft();
    }
    if (push) history.pushState({}, "", routeURL(route));
    for (const name of Object.keys(viewTabs))
      $("page-" + name).hidden = name !== route.view;
    for (const panel of document.querySelectorAll("[data-pane]"))
      panel.hidden = panel.dataset.pane !== route.view + "/" + route.tab;
    for (const link of document.querySelectorAll("[data-view]")) {
      const selected =
        link.dataset.view === route.view &&
        (!link.dataset.tab || link.dataset.tab === route.tab);
      if (selected) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
      link.href = routeURL({
        session: sid,
        view: link.dataset.view,
        tab: link.dataset.tab || viewTabs[link.dataset.view][0] || "",
      });
    }
    $("page-title").textContent = viewTitles[route.view];
    document.title = viewTitles[route.view] + " · Агент";
    closeMenu();
    if (push) $("page-title").focus();
    if (previous !== sid) refresh();
  }
  $("new-replies").onclick = () => {
    const scroll = $("chat-scroll");
    scroll.scrollTop = scroll.scrollHeight;
    $("new-replies").hidden = true;
  };
  $("chat-scroll").addEventListener(
    "scroll",
    () => {
      const scroll = $("chat-scroll");
      if (scroll.scrollHeight - scroll.clientHeight - scroll.scrollTop < 64)
        $("new-replies").hidden = true;
    },
    { passive: true },
  );
  function closeMenu() {
    $("sidebar").classList.remove("is-open");
    $("menu").setAttribute("aria-expanded", "false");
  }
  $("menu").onclick = () => {
    const open = $("sidebar").classList.toggle("is-open");
    $("menu").setAttribute("aria-expanded", String(open));
  };
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeMenu();
  });
  document.addEventListener("click", (e) => {
    const link = e.target.closest("a[data-view], #sessions a");
    if (
      link &&
      !e.ctrlKey &&
      !e.metaKey &&
      !e.shiftKey &&
      !e.altKey &&
      e.button === 0
    ) {
      e.preventDefault();
      setRoute(routeFromURL(link.href));
    } else if (!e.target.closest("#sidebar,#menu")) closeMenu();
  });
  window.onpopstate = () => {
    setRoute(routeFromURL(location.href), false);
    refresh();
  };
  window.addEventListener("beforeunload", (e) => {
    saveDraft();
    if (settingsDirty) {
      e.preventDefault();
      e.returnValue = "";
    }
  });
  $("prompt").oninput = saveDraft;
  $("prompt").onkeydown = (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey) && !e.isComposing) {
      e.preventDefault();
      $("composer").requestSubmit();
    }
  };
  $("settings").oninput = () => {
    settingsDirty = true;
    $("settings-feedback").textContent = "Есть несохранённые изменения";
  };
  $("settings-model").onchange = () => {
    $("model").value = $("settings-model").value;
    settingsDirty = true;
  };
  $("model").onchange = () => {
    $("settings-model").value = $("model").value;
  };
  function setTheme(theme) {
    document.documentElement.dataset.theme = theme;
    document.querySelector('meta[name="theme-color"]').content =
      theme === "dark" ? "#131820" : "#ffffff";
    $("theme").querySelector("span").textContent =
      theme === "dark" ? "Светлая тема" : "Тёмная тема";
    localStorage.setItem("theme", theme);
  }
  setTheme(localStorage.getItem("theme") || "light");
  $("theme").onclick = () =>
    setTheme(
      document.documentElement.dataset.theme === "dark" ? "light" : "dark",
    );
  function highlighted(code, language) {
    const pre = node("pre", ""),
      content = node("code", "");
    for (const token of codeTokens(code, language)) {
      const span = node("span", token.text);
      if (token.kind) span.className = "token-" + token.kind;
      content.append(span);
    }
    pre.append(content);
    pre.tabIndex = 0;
    pre.setAttribute("aria-label", "Код, " + language);
    return pre;
  }
  async function copyCode(code, button) {
    try {
      await navigator.clipboard.writeText(code);
      notify("Код скопирован");
      if (button) {
        const label = button.textContent;
        button.textContent = "Скопировано";
        setTimeout(() => (button.textContent = label), 1800);
      }
    } catch {
      notify("Не удалось скопировать. Выделите код и нажмите Ctrl / ⌘ + C.");
    }
  }
  function codeBlock(code, language, controls = true) {
    const block = node("div", "");
    block.className = "code-block";
    const heading = node("div", "");
    heading.className = "code-heading";
    heading.append(node("span", language === "text" ? "Текст" : language));
    if (controls) {
      const copy = node("button", "Копировать");
      copy.type = "button";
      copy.onclick = () => copyCode(code, copy);
      const open = node("button", "Развернуть");
      open.type = "button";
      open.onclick = () => openCode(code, language, true, open);
      heading.append(copy, open);
    }
    block.append(heading, highlighted(code, language));
    return block;
  }
  function renderToolStep(step, open) {
    const details = node("details", "");
    details.className = "tool-step";
    details.id = "tool-" + step.runId + "-" + step.id;
    details.open = open.has(details.id);
    const title =
      {
        bash: "Команда",
        read_file: "Чтение",
        write_file: "Запись",
        copy_file: "Копирование",
        list_files: "Файлы",
        delete_file: "Удаление",
        load_skill: "Скилл",
      }[step.name] || step.name;
    const arg = step.arguments;
    const preview =
      step.name === "bash"
        ? arg.command
        : step.name === "copy_file"
          ? `${arg.source} → ${arg.path}`
          : arg.path || arg.skill_name || JSON.stringify(arg);
    const summary = node("summary", "");
    const label = node("span", title);
    label.className = "tool-kind";
    const command = node("code", preview);
    command.className = "tool-preview";
    command.title = preview;
    const status = node(
      "span",
      {
        done: "Готово",
        error: "Ошибка",
        denied: "Отклонено",
        rejected: "Отклонено",
        failed: "Сбой",
        running: "Выполняется…",
        pending: "В очереди",
        started: "Выполняется…",
        awaiting_confirmation: "Нужно решение",
        uncertain: "Нужно решение",
      }[step.status] || step.status,
    );
    status.className = "tool-status";
    status.dataset.state = step.status;
    const disclosure = node("span", "Подробнее");
    disclosure.className = "tool-disclosure";
    summary.append(label, command, status, disclosure);
    const body = node("div", "");
    body.className = "tool-body";
    body.append(
      codeBlock(
        step.name === "bash"
          ? String(arg.command || "")
          : JSON.stringify(arg, null, 2),
        step.name === "bash" ? "bash" : "json",
      ),
    );
    if (step.result !== null) {
      body.append(node("h3", "Результат"));
      const result = step.result;
      const output =
        step.name === "bash"
          ? `Код выхода: ${result.exit_code ?? "нет"}\n${result.stdout || ""}${result.stderr || ""}${result.error || ""}`
          : JSON.stringify(result, null, 2);
      body.append(node("pre", output));
    } else
      body.append(
        node(
          "p",
          step.status === "awaiting_confirmation"
            ? "Ожидает вашего решения."
            : "Результат появится после выполнения.",
        ),
      );
    details.append(summary, body);
    return details;
  }
  function renderMessage(content) {
    const body = node("div", "");
    body.className = "message-body";
    for (const part of messageParts(content)) {
      if (part.type === "code") {
        body.append(codeBlock(part.text, part.language));
        continue;
      }
      const prose = node("div", "");
      prose.className = "prose";
      const chunks = part.text.split(/(\*\*[^*\n]+\*\*|`[^`\n]+`)/g);
      for (const chunk of chunks)
        prose.append(
          chunk.startsWith("**") && chunk.endsWith("**")
            ? node("strong", chunk.slice(2, -2))
            : chunk.startsWith("`") && chunk.endsWith("`")
              ? node("code", chunk.slice(1, -1))
              : document.createTextNode(chunk),
        );
      body.append(prose);
    }
    return body;
  }
  function emptyChat() {
    const box = node("div", "");
    box.className = "empty-chat";
    const mark = node("div", "");
    mark.className = "empty-mark";
    const icon = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    const use = document.createElementNS("http://www.w3.org/2000/svg", "use");
    use.setAttribute("href", "#i-code");
    icon.append(use);
    mark.append(icon);
    mark.setAttribute("aria-hidden", "true");
    box.append(
      mark,
      node("h2", "Над чем поработаем?"),
      node(
        "p",
        "Поставьте задачу по проекту. Агент подберёт скиллы, предложит изменения и покажет результат.",
      ),
    );
    const suggestions = node("div", "");
    suggestions.className = "suggestions";
    for (const text of [
      "Разбери структуру проекта",
      "Проверь расчёт скидки и запусти тесты",
      "Составь отчёт о зависимостях",
    ]) {
      const button = node("button", text);
      button.type = "button";
      button.onclick = () => {
        $("prompt").value = text;
        saveDraft();
        $("prompt").focus();
      };
      suggestions.append(button);
    }
    box.append(suggestions);
    return box;
  }
  function codeLines() {
    const text = codeWindow.current.code;
    $("code-lines").textContent =
      new Intl.NumberFormat("ru").format(text ? text.split("\n").length : 0) +
      " строк";
  }
  function openCode(code, language, readOnly, opener) {
    codeOpener = opener;
    ({ code, language } = codeWindow.open(readOnly, code, language));
    $("code-title").textContent = readOnly ? "Просмотр кода" : "Вставить код";
    $("code-hint").textContent = readOnly
      ? "Исходный текст сохранён. Копируйте целиком или выделите нужный фрагмент."
      : "Выберите язык. Код появится в сообщении отдельным блоком.";
    $("code-language").value = language;
    $("code-language").disabled = readOnly;
    $("code-input").value = code;
    $("code-input").hidden = readOnly;
    $("code-preview").hidden = !readOnly;
    $("format-code").hidden = readOnly;
    $("format-code").disabled = language !== "json";
    $("attach-code").hidden = readOnly;
    $("code-error").textContent = "";
    $("code-preview").replaceChildren(codeBlock(code, language, false));
    codeLines();
    updateWrap();
    $("code-dialog").showModal();
    if (!readOnly) $("code-input").focus();
    else $("close-code").focus();
  }
  function updateWrap() {
    const wrap = $("code-wrap").checked;
    $("code-input").style.whiteSpace = wrap ? "pre-wrap" : "pre";
    const pre = $("code-preview").querySelector("pre");
    if (pre) {
      pre.style.whiteSpace = wrap ? "pre-wrap" : "pre";
      pre.style.overflowWrap = wrap ? "anywhere" : "normal";
    }
  }
  $("code-wrap").onchange = updateWrap;
  $("insert-code").onclick = () =>
    openCode("", "python", false, $("insert-code"));
  $("close-code").onclick = () => $("code-dialog").close();
  $("code-dialog").addEventListener("close", () => {
    if (codeOpener?.isConnected) codeOpener.focus();
  });
  function saveCodeDraft() {
    codeWindow.updateDraft($("code-input").value, $("code-language").value);
    codeLines();
  }
  $("code-language").onchange = () => {
    saveCodeDraft();
    $("format-code").disabled = $("code-language").value !== "json";
    $("code-error").textContent = "";
  };
  $("code-input").oninput = saveCodeDraft;
  $("format-code").onclick = () => {
    try {
      $("code-input").value = formatCode(
        $("code-input").value,
        $("code-language").value,
      );
      $("code-error").textContent = "";
      saveCodeDraft();
    } catch {
      $("code-error").textContent =
        "Некорректный JSON. Проверьте кавычки, запятые и скобки.";
      $("code-input").focus();
    }
  };
  $("copy-code").onclick = () =>
    copyCode(codeWindow.current.code, $("copy-code"));
  $("attach-code").onclick = () => {
    const code = $("code-input").value;
    if (!code.trim()) {
      $("code-error").textContent = "Вставьте код перед добавлением.";
      return;
    }
    const prompt = $("prompt");
    const start = prompt.selectionStart,
      end = prompt.selectionEnd;
    prompt.setRangeText(
      (start && prompt.value[start - 1] !== "\n" ? "\n" : "") +
        codeFence(code, $("code-language").value) +
        "\n",
      start,
      end,
      "end",
    );
    saveDraft();
    $("code-dialog").close();
    codeWindow.clearDraft();
    $("code-input").value = "";
    prompt.focus();
  };
  loadDraft();
  setRoute(currentRoute, false);

  async function poll() {
    await refresh();
    setTimeout(poll, 2000);
  }
  poll();
}
