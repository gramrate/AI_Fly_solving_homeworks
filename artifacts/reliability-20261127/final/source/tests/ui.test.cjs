const { test } = require("node:test");
const assert = require("node:assert/strict");
const {
  messageParts,
  codeFence,
  codeTokens,
  formatCode,
  routeFromURL,
  routeURL,
} = require("../agent/static/app.js");

test("fenced Python is separated from prose without losing indentation or newlines", () => {
  assert.deepEqual(
    messageParts("Ответ\n```python\ndef f():\n    return 1\n```\nГотово"),
    [
      { type: "text", text: "Ответ\n" },
      { type: "code", language: "python", text: "def f():\n    return 1\n" },
      { type: "text", text: "\nГотово" },
    ],
  );
});
test("unfinished code remains visible and long fences may contain shorter fences", () => {
  assert.equal(messageParts("```py\nprint(1)")[0].text, "print(1)");
  const source = 'print("```")\n';
  assert.equal(messageParts(codeFence(source, "python"))[0].text, source);
  assert.equal(
    messageParts("~~~~js\nconst x = 1;\n~~~~")[0].language,
    "javascript",
  );
});
test("language labels are normalized and unknown language remains plain text", () => {
  assert.equal(
    messageParts("```<img onerror=alert(1)>\n<script>x</script>\n```")[0]
      .language,
    "text",
  );
  assert.equal(messageParts("```js\nconst a=1\n```")[0].language, "javascript");
});
test("highlighting never changes code, including HTML-looking input", () => {
  for (const language of ["python", "javascript", "json", "bash", "text"]) {
    const source = '<script>alert("x")</script>\n# class 42\nreturn True';
    assert.equal(
      codeTokens(source, language)
        .map((t) => t.text)
        .join(""),
      source,
    );
  }
});
test("JSON formatting preserves values and rejects invalid input", () => {
  assert.equal(
    formatCode('{"name":"тест","n":2}', "json"),
    '{\n  "name": "тест",\n  "n": 2\n}',
  );
  assert.throws(() => formatCode("{", "json"));
  assert.equal(formatCode("  print(1)\n", "python"), "  print(1)\n");
});
test("multiple code blocks and prose survive round trip", () => {
  const parts = messageParts("```json\n{}\n```\nи\n```bash\necho yes\n```");
  assert.equal(parts.filter((p) => p.type === "code").length, 2);
  assert.equal(parts[1].text, "\nи\n");
});
test("navigation retains selected session and validates page and subpage", () => {
  assert.deepEqual(
    routeFromURL("http://local/?session=abc&view=settings&tab=mcp"),
    { session: "abc", view: "settings", tab: "mcp" },
  );
  assert.deepEqual(routeFromURL("http://local/?view=bad&tab=bad"), {
    session: null,
    view: "chat",
    tab: "",
  });
  const url = routeURL({ session: "abc", view: "skills", tab: "updates" });
  assert.deepEqual(routeFromURL("http://local/" + url), {
    session: "abc",
    view: "skills",
    tab: "updates",
  });
  assert.equal(
    routeFromURL("http://local/?view=settings&tab=updates").tab,
    "general",
  );
});

test("previewing another block cannot overwrite the code editor draft", () => {
  const { CodeWindow } = require("../agent/static/app.js");
  const editor = new CodeWindow();
  editor.open(false);
  editor.updateDraft("def draft():\n    pass\n", "python");
  editor.open(true, '{"answer": 42}', "json");
  assert.equal(editor.current.code, '{"answer": 42}');
  assert.equal(editor.current.readOnly, true);
  editor.open(false);
  assert.deepEqual(editor.current, {
    code: "def draft():\n    pass\n",
    language: "python",
    readOnly: false,
  });
  editor.clearDraft();
  editor.open(false);
  assert.equal(editor.current.code, "");
});

test("new output follows the bottom but preserves the reading position in history", () => {
  const { transcriptPosition } = require("../agent/static/app.js");
  assert.deepEqual(
    transcriptPosition({ top: 700, height: 300, total: 1000 }, false),
    { follow: true, top: 700 },
  );
  assert.deepEqual(
    transcriptPosition({ top: 100, height: 300, total: 1000 }, false),
    { follow: false, top: 100 },
  );
  assert.deepEqual(
    transcriptPosition({ top: 100, height: 300, total: 1000 }, true),
    { follow: true, top: 100 },
  );
});

test("tool activity survives reload, keeps order and joins results by run and call", () => {
  const { toolActivity } = require("../agent/static/app.js");
  const events = [
    {
      type: "tool_call",
      run_id: "one",
      data: {
        id: "same",
        name: "bash",
        arguments: { command: "python3 -m unittest -v" },
      },
    },
    {
      type: "tool_call",
      run_id: "two",
      data: { id: "same", name: "read_file", arguments: { path: "main.go" } },
    },
    {
      type: "tool_result",
      run_id: "one",
      data: {
        id: "same",
        ok: false,
        status: "done",
        result: { exit_code: 1, stderr: "FAIL" },
      },
    },
  ];
  const rows = toolActivity(JSON.parse(JSON.stringify(events)), "one", null);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].arguments.command, "python3 -m unittest -v");
  assert.equal(rows[0].status, "error");
  assert.equal(rows[0].result.stderr, "FAIL");
  const pending = toolActivity(events, "two", {
    run_id: "two",
    calls: { same: { status: "awaiting_confirmation" } },
  });
  assert.equal(pending[0].status, "awaiting_confirmation");
});
