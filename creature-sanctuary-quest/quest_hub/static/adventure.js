/* One-page Scratch-style adventure */
(function () {
  function $(sel, root) {
    return (root || document).querySelector(sel);
  }
  function $all(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }

  var state = {
    step: (window.QUEST && window.QUEST.step) || "welcome",
    completed: new Set((window.QUEST && window.QUEST.completed) || []),
    terminal: Object.assign({}, (window.QUEST && window.QUEST.terminal) || {}),
    world: (window.QUEST && window.QUEST.world) || {},
    steps: (window.QUEST && window.QUEST.steps) || [],
    selectedPack: null,
    playClicks: new Set(),
    feedOrder: [],
  };

  function showToast(el, msg, ok) {
    if (!el) return;
    el.className = "toast " + (ok ? "ok" : "bad");
    el.textContent = msg;
  }

  function renderDots() {
    var host = $("#dots");
    if (!host) return;
    host.innerHTML = "";
    state.steps.forEach(function (id, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "dot";
      b.title = id;
      var idx = state.steps.indexOf(state.step);
      if (state.completed.has(id)) b.classList.add("done");
      if (id === state.step) b.classList.add("now");
      var allowed = i <= idx || state.completed.has(id);
      b.disabled = !allowed;
      b.addEventListener("click", function () {
        if (!allowed) return;
        gotoStep(id);
      });
      host.appendChild(b);
    });
  }

  function showPanel() {
    $all(".panel").forEach(function (p) {
      p.classList.toggle("active", p.dataset.step === state.step);
    });
    renderDots();
    updateWorldChip();
    updatePlayLabels();
    unlockTerminalBelts();
    var area = $("#codeArea");
    if (state.step === "code_lab" && area && !area.value.trim()) {
      area.value = (window.QUEST && window.QUEST.codeTemplate) || "";
    }
    if (state.step === "graduate") {
      loadStageRoadmap();
    }
  }

  function gotoStep(id) {
    return fetch("/api/goto/" + id, { method: "POST" })
      .then(function (res) { return res.json(); })
      .then(function (data) {
        if (data.ok) {
          state.step = data.step;
          showPanel();
        }
      })
      .catch(function (err) {
        console.error(err);
        alert("Could not change step. Is the server running?");
      });
  }

  function completeStep(id) {
    return fetch("/api/complete/" + id, { method: "POST" })
      .then(function (res) { return res.json(); })
      .then(function (data) {
        if (data.ok) {
          state.completed = new Set(data.completed || []);
          state.step = data.step;
          showPanel();
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      })
      .catch(function (err) {
        console.error(err);
        alert("Could not save progress. Is the server running?");
      });
  }

  function updateWorldChip() {
    var chip = $("#worldChip");
    if (!chip) return;
    chip.textContent = "World: " + (state.world.theme || "…");
  }

  function updatePlayLabels() {
    var w = state.world || {};
    var stats = w.stats || {};
    var actions = w.actions || {};
    var title = $("#petTitle");
    if (title) title.textContent = (w.default_name || "Buddy") + " the " + (w.default_type || "Spark");
    var ln = $("#lblNeed");
    if (ln) ln.textContent = (stats.hunger && stats.hunger.label) || "Need";
    var le = $("#lblEnergy");
    if (le) le.textContent = (stats.energy && stats.energy.label) || "Energy";
    var bf = $("#btnFeed");
    if (bf) bf.textContent = (actions.feed && actions.feed.label) || "Care";
    var br = $("#btnRest");
    if (br) br.textContent = (actions.rest && actions.rest.label) || "Rest";
    var bt = $("#btnTrain");
    if (bt) bt.textContent = (actions.train && actions.train.label) || "Train";
  }

  var pet = { hunger: 50, energy: 50, xp: 0 };
  function renderPet(msg) {
    var bn = $("#barNeed");
    var be = $("#barEnergy");
    var xp = $("#xpLine");
    if (bn) bn.value = pet.hunger;
    if (be) be.value = pet.energy;
    if (xp) xp.textContent = "XP: " + pet.xp;
    if (msg) {
      var log = $("#playLog");
      if (log) log.textContent = msg;
    }
    var next = $("#playNext");
    if (next && state.playClicks.size >= 3) next.disabled = false;
  }

  function renderFeedStack() {
    var host = $("#feedStack");
    if (!host) return;
    host.innerHTML = "";
    state.feedOrder.forEach(function (id) {
      var label =
        id === "hunger" ? "change hunger by -20 (min 0)" :
        id === "xp" ? "change xp by +10" : "delete the pet";
      var cls = id === "hunger" ? "motion" : id === "xp" ? "looks" : "control";
      var div = document.createElement("div");
      div.className = "block " + cls;
      div.textContent = label;
      host.appendChild(div);
    });
    var ok = state.feedOrder.length === 2 && state.feedOrder[0] === "hunger" && state.feedOrder[1] === "xp";
    var feedNext = $("#feedNext");
    if (feedNext) feedNext.disabled = !ok;
    if (state.feedOrder.indexOf("wrong") !== -1) {
      showToast($("#feedToast"), "That block would break the game — leave it out!", false);
      state.feedOrder = state.feedOrder.filter(function (x) { return x !== "wrong"; });
      renderFeedStack();
    } else if (ok) {
      showToast($("#feedToast"), "Perfect stack!", true);
    }
  }

  function unlockTerminalBelts() {
    var order = ["meet_terminal", "python_version", "pip_install", "run_stage1", "run_pytest"];
    var unlocked = 0;
    for (var i = 0; i < order.length; i++) {
      if (state.terminal[order[i]]) unlocked = i + 1;
      else break;
    }
    $all(".belt").forEach(function (el) {
      var need = Number(el.dataset.belt);
      el.classList.toggle("locked", need > unlocked);
    });
  }

  function statusLabel(status) {
    if (status === "done") return "Done";
    if (status === "current") return "Your turn";
    if (status === "locked") return "Locked";
    return status || "";
  }

  function renderStageRoadmap(stages) {
    var host = $("#stageRoadmap");
    if (!host) return;
    if (!stages || !stages.length) {
      host.innerHTML = "<p class='muted'>Could not load stages.</p>";
      return;
    }
    host.innerHTML = "";
    stages.forEach(function (s) {
      var card = document.createElement("article");
      card.className = "stage-card-mini status-" + (s.status || "locked");
      var skills = (s.skills || []).join(" · ");
      card.innerHTML =
        "<div class='stage-head'>" +
        "<strong>Stage " + s.num + " · " + s.short + "</strong>" +
        "<span class='pill'>" + statusLabel(s.status) + "</span>" +
        "</div>" +
        "<p>" + (s.why || "") + "</p>" +
        (skills ? "<p class='muted'>" + skills + "</p>" : "") +
        "<code class='cmd'>" + (s.do || "") + "</code>" +
        "<div class='nav-row'>" +
        "<button type='button' class='secondary check-stage-btn' data-stage-id='" + s.id + "'" +
        (s.status === "locked" ? " disabled" : "") +
        ">" + (s.passed ? "Re-check" : "Check this stage") + "</button>" +
        "</div>";
      host.appendChild(card);
    });
    $all(".check-stage-btn", host).forEach(function (btn) {
      btn.addEventListener("click", function () {
        checkStage(btn.dataset.stageId, btn);
      });
    });
  }

  function loadStageRoadmap() {
    return fetch("/api/stages")
      .then(function (res) { return res.json(); })
      .then(function (data) {
        if (data.ok) renderStageRoadmap(data.stages);
      })
      .catch(function () {
        var host = $("#stageRoadmap");
        if (host) host.innerHTML = "<p class='muted'>Roadmap needs the Quest Hub server.</p>";
      });
  }

  function checkStage(stageId, btn) {
    if (btn) {
      btn.disabled = true;
      btn.textContent = "Running pytest…";
    }
    return fetch("/api/check-stage/" + stageId, { method: "POST" })
      .then(function (res) { return res.json().then(function (data) { return { res: res, data: data }; }); })
      .then(function (pair) {
        var data = pair.data || {};
        if (!pair.res.ok) {
          showToast($("#stageToast"), data.error || "Could not check stage", false);
        } else if (data.passed) {
          showToast($("#stageToast"), "Stage passed! Next folder unlocked.", true);
        } else {
          showToast(
            $("#stageToast"),
            "Not green yet — read MISSION.md and fix starter.py. See log below.",
            false
          );
          var el = $("#stageToast");
          if (el && data.log) {
            el.innerHTML =
              el.textContent +
              "<pre class='ref-body' style='max-height:180px;overflow:auto'>" +
              String(data.log).replace(/</g, "&lt;") +
              "</pre>";
          }
        }
        return loadStageRoadmap();
      })
      .catch(function () {
        showToast($("#stageToast"), "Check failed — is the server running?", false);
      })
      .finally(function () {
        if (btn) {
          btn.disabled = false;
          btn.textContent = "Check this stage";
        }
      });
  }

  function claimBelt(id) {
    return fetch("/api/terminal/" + id, { method: "POST" })
      .then(function (res) { return res.json().then(function (data) { return { res: res, data: data }; }); })
      .then(function (pair) {
        if (!pair.res.ok) {
          showToast($("#termToast"), (pair.data && pair.data.error) || "Finish the earlier belt first", false);
          return;
        }
        state.terminal[id] = true;
        showToast($("#termToast"), "Belt earned!", true);
        unlockTerminalBelts();
        if (id === "run_pytest") {
          state.step = "graduate";
          state.completed.add("terminal");
          state.completed.add("graduate");
          showPanel();
        }
      });
  }

  var hintIndex = {};

  function wireHints() {
    $all(".hint-box").forEach(function (box) {
      var stepId = box.dataset.hintStep;
      hintIndex[stepId] = 0;
      var btn = box.querySelector(".hint-btn");
      var list = box.querySelector(".hint-list");
      if (!btn || !list) return;
      btn.addEventListener("click", function () {
        var hints = (window.QUEST.hints && window.QUEST.hints[stepId]) || [];
        if (!hints.length) {
          list.hidden = false;
          list.innerHTML = "<li>Open Helper (top right) for cheat sheets.</li>";
          return;
        }
        if (hintIndex[stepId] < hints.length) {
          list.hidden = false;
          var li = document.createElement("li");
          li.textContent = hints[hintIndex[stepId]];
          list.appendChild(li);
          hintIndex[stepId] += 1;
          btn.textContent =
            hintIndex[stepId] < hints.length
              ? "💡 Another hint (" + (hints.length - hintIndex[stepId]) + " left)"
              : "💡 All hints shown — try Helper";
        } else {
          openHelper(stepId === "code_lab" ? "recipes" : null);
        }
      });
    });
  }

  function openHelper(focusId) {
    var drawer = $("#helperDrawer");
    var scrim = $("#helperScrim");
    if (drawer) drawer.hidden = false;
    if (scrim) scrim.hidden = false;
    if (focusId) {
      var el = document.getElementById("ref-" + focusId);
      if (el) {
        el.open = true;
        el.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    }
  }

  function closeHelper() {
    var drawer = $("#helperDrawer");
    var scrim = $("#helperScrim");
    if (drawer) drawer.hidden = true;
    if (scrim) scrim.hidden = true;
  }

  function wire() {
    wireHints();

    ["helperOpen", "helperOpen2", "helperOpen3"].forEach(function (id) {
      var b = document.getElementById(id);
      if (!b) return;
      b.addEventListener("click", function () {
        openHelper(id === "helperOpen2" ? "recipes" : null);
      });
    });
    var hc = $("#helperClose");
    if (hc) hc.addEventListener("click", closeHelper);
    var scrim = $("#helperScrim");
    if (scrim) scrim.addEventListener("click", closeHelper);

    $all("[data-complete]").forEach(function (btn) {
      btn.addEventListener("click", function () { completeStep(btn.dataset.complete); });
    });
    $all("[data-goto]").forEach(function (btn) {
      btn.addEventListener("click", function () { gotoStep(btn.dataset.goto); });
    });

    $all("#packChoices .choice").forEach(function (btn) {
      btn.addEventListener("click", function () {
        $all("#packChoices .choice").forEach(function (b) { b.classList.remove("selected"); });
        btn.classList.add("selected");
        state.selectedPack = btn.dataset.pack;
        if (state.selectedPack) {
          var input = $("#themeInput");
          if (input) input.value = state.selectedPack.replace(/_/g, " ");
        }
      });
    });

    var saveBtn = $("#saveWorldBtn");
    if (saveBtn) {
      saveBtn.addEventListener("click", function () {
        var body = {
          theme: (($("#themeInput") && $("#themeInput").value.trim()) || "My World"),
          entity_word: (($("#entityInput") && $("#entityInput").value.trim()) || "hero"),
          pack: state.selectedPack || "",
          types: ["Spark", "Echo", "Pixel"],
        };
        fetch("/api/world", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(body),
        })
          .then(function (res) { return res.json(); })
          .then(function (data) {
            if (data.ok) {
              state.world = data.world;
              state.completed = new Set(data.completed || []);
              state.step = data.step || "play";
              showToast($("#worldToast"), "World saved! Story locked in.", true);
              showPanel();
              window.scrollTo({ top: 0, behavior: "smooth" });
            } else {
              showToast($("#worldToast"), "Save failed.", false);
            }
          })
          .catch(function () {
            showToast($("#worldToast"), "Save failed — is the server running?", false);
          });
      });
    }

    var btnFeed = $("#btnFeed");
    if (btnFeed) {
      btnFeed.addEventListener("click", function () {
        pet.hunger = Math.max(0, pet.hunger - 20);
        pet.xp += 10;
        state.playClicks.add("feed");
        renderPet("Care: need down, XP up");
      });
    }
    var btnRest = $("#btnRest");
    if (btnRest) {
      btnRest.addEventListener("click", function () {
        pet.energy = Math.min(100, pet.energy + 25);
        pet.hunger = Math.min(100, pet.hunger + 10);
        state.playClicks.add("rest");
        renderPet("Rest: energy up");
      });
    }
    var btnTrain = $("#btnTrain");
    if (btnTrain) {
      btnTrain.addEventListener("click", function () {
        if (pet.energy >= 20) {
          pet.energy -= 20;
          pet.hunger = Math.min(100, pet.hunger + 15);
          pet.xp += 30;
          state.playClicks.add("train");
          renderPet("Train: big XP!");
        } else {
          renderPet("Too tired — Rest first.");
        }
      });
    }

    $all(".quiz").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var ok = btn.dataset.ans === "30";
        showToast($("#varToast"), ok ? "Yes! 50 - 20 = 30." : "Not quite — start at 50, subtract 20.", ok);
        var next = $("#varNext");
        if (next) next.disabled = !ok;
      });
    });
    $all(".quiz2").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var ok = btn.dataset.ans === "energy";
        showToast($("#bagToast"), ok ? "Right — open the energy pocket only." : "That pocket is something else.", ok);
        var next = $("#bagNext");
        if (next) next.disabled = !ok;
      });
    });
    $all(".quiz3").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var ok = btn.dataset.ans === "no";
        showToast($("#ifToast"), ok ? "Correct — the if gate blocks Train." : "10 is less than 20, so Train should stop.", ok);
        var next = $("#ifNext");
        if (next) next.disabled = !ok;
      });
    });

    $all(".feed-piece").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.feedOrder.push(btn.dataset.id);
        renderFeedStack();
      });
    });
    var feedReset = $("#feedReset");
    if (feedReset) {
      feedReset.addEventListener("click", function () {
        state.feedOrder = [];
        var t = $("#feedToast");
        if (t) t.textContent = "";
        renderFeedStack();
      });
    }

    var runLab = $("#runLab");
    if (runLab) {
      runLab.addEventListener("click", function () {
        fetch("/api/code-lab", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ code: $("#codeArea").value }),
        })
          .then(function (res) { return res.json(); })
          .then(function (data) {
            var el = $("#labToast");
            if (!el) return;
            el.className = "toast " + (data.passed ? "ok" : "bad");
            el.innerHTML = (data.log || []).map(function (l) { return "<div>" + l + "</div>"; }).join("");
            if (data.passed) {
              state.completed.add("code_lab");
              setTimeout(function () { completeStep("code_lab"); }, 400);
            }
          });
      });
    }

    $all(".belt-btn").forEach(function (btn) {
      btn.addEventListener("click", function () { claimBelt(btn.dataset.beltId); });
    });
    var autoPy = $("#autoPy");
    if (autoPy) {
      autoPy.addEventListener("click", function () {
        fetch("/api/check-python", { method: "POST" })
          .then(function (res) { return res.json(); })
          .then(function (data) {
            if (data.ok) {
              state.terminal.python_version = true;
              showToast($("#termToast"), "Found " + data.version, true);
              unlockTerminalBelts();
            } else {
              showToast($("#termToast"), data.error || "Could not detect Python", false);
            }
          });
      });
    }

    var refreshStages = $("#refreshStages");
    if (refreshStages) {
      refreshStages.addEventListener("click", function () { loadStageRoadmap(); });
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    var area = $("#codeArea");
    if (area && window.QUEST && window.QUEST.codeTemplate) {
      area.value = window.QUEST.codeTemplate;
    }
    wire();
    showPanel();
    renderPet();
  });
})();
