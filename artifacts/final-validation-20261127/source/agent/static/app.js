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
  working = false;
document.documentElement.dataset.theme =
  localStorage.getItem("theme") || "light";
$("theme").onclick = () => {
  const theme =
    document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = theme;
  localStorage.setItem("theme", theme);
};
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
  } catch (e) {
    $("error").textContent = e.message;
  }
}
$("new").onclick = async () => {
  try {
    const s = await api("/api/action", { action: "create" });
    sid = s.session_id;
    history.pushState({}, "", `?session=${sid}`);
    await refresh();
  } catch (e) {
    $("error").textContent = e.message;
  }
};
$("composer").onsubmit = async (e) => {
  e.preventDefault();
  if (!sid || working) return;
  const text = $("prompt").value;
  await action("message", { text, model: $("model").value });
  if (!$("error").textContent) $("prompt").value = "";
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
  try {
    await action("settings", {
      model: $("model").value,
      source: $("source").value,
      market_enabled: $("market-enabled").checked,
      auto_update: $("auto-update").checked,
      mcp_servers: JSON.parse($("mcp-config").value || "{}"),
      disabled_skills: $("disabled-skills")
        .value.split(",")
        .map((s) => s.trim())
        .filter(Boolean),
    });
  } catch (error) {
    $("error").textContent = "Проверьте JSON настроек: " + error.message;
  }
};
$("resume").onclick = () => action("resume", decision);
$("approve").onclick = () => action("approve", decision);
$("deny").onclick = () => action("deny", decision);
window.onpopstate = () => {
  sid = new URLSearchParams(location.search).get("session");
  refresh();
};
async function refresh() {
  try {
    const data = await api(
      "/api/state" + (sid ? "?session=" + encodeURIComponent(sid) : ""),
    );
    const snapshot = JSON.stringify(data);
    if (snapshot === lastSnapshot) return;
    lastSnapshot = snapshot;
    working = data.busy;
    for (const id of ["approve", "deny", "eval", "market-check"])
      $(id).disabled = working;
    $("resume").hidden = working || data.run?.status !== "running";
    $("error").textContent = data.error || "";
    $("status").textContent = working
      ? "Агент выполняет задачу…"
      : data.run
        ? `Запуск: ${labels[data.run.status] || data.run.status}`
        : "Выберите или создайте сессию";
    $("send").disabled = working || !sid;
    $("sessions").replaceChildren(
      ...data.sessions.map((s) => {
        const a = node("a", s.title);
        a.href = "?session=" + s.session_id;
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
    }
    if (!settingsLoaded) {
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
      $("messages").replaceChildren(
        ...(
          data.dialogue ||
          data.run.messages.filter(
            (m) => m.role === "user" || (m.role === "assistant" && m.content),
          )
        ).map((m) => {
          const el = node("div", "");
          el.className = "message";
          el.append(
            node("strong", m.role === "user" ? "Вы" : "Агент"),
            node("span", m.content),
          );
          return el;
        }),
      );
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
      $("messages").replaceChildren(
        node("p", "Поставьте первую задачу в этой сессии."),
      );
      $("confirmation").hidden = true;
      $("pending").textContent = "";
    }
    $("stats").replaceChildren();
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
          link.href = "#event-" + id;
          link.onclick = () => {
            const target = $("event-" + id);
            if (target) target.open = true;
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
async function poll() {
  await refresh();
  setTimeout(poll, 2000);
}
poll();
