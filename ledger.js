/* THE COST LEDGER — a transparent what-if, not a forecast.
   Data is generated from cost-model.json by build_site.py. */
(function () {
  "use strict";

  var model = window.COST_MODEL;
  if (!model) return;

  var scenarios = {};
  model.scenarios.forEach(function (s) { scenarios[s.id] = s; });

  var tabs = Array.prototype.slice.call(document.querySelectorAll("[data-scenario-tab]"));
  var slider = document.getElementById("bill-range");
  var rangeLabel = document.getElementById("range-label");
  var rangeValue = document.getElementById("range-value");
  var rangeNote = document.getElementById("range-note");
  var resultScope = document.getElementById("calc-result-scope");
  var resultRange = document.getElementById("calc-result-range");
  var resultDetail = document.getElementById("calc-result-detail");
  var resultCaveat = document.getElementById("calc-result-caveat");
  var rebuildWrap = document.getElementById("rebuild-wrap");
  var rebuild = document.getElementById("include-rebuild");

  if (!tabs.length || !slider || !resultRange) return;

  var currentId = "pressure";
  var hasRebuild = false;

  function moneyB(n) {
    // Input is billions of 2026 dollars. Keep it readable and clearly rounded.
    if (n >= 1000) {
      return "$" + (n / 1000).toFixed(n >= 10000 ? 1 : 2).replace(/\.0+$|(\.\d*?)0+$/, "$1") + "T";
    }
    if (n >= 100) return "$" + Math.round(n) + "B";
    if (n >= 0.1) return "$" + n.toFixed(1).replace(/\.0$/, "") + "B";
    return "$" + Math.round(n * 1000) + "M";
  }

  function moneyRangeB(n) {
    // Range endpoints get less precision than point estimates: at $10B+ we
    // round to the nearest billion, because the inputs do not support decimals.
    if (n >= 1000) return moneyB(n);
    if (n >= 10) return "$" + Math.round(n) + "B";
    if (n >= 1) return "$" + n.toFixed(1) + "B";
    if (n >= 0.1) return "$" + n.toFixed(1) + "B";
    return "$" + Math.round(n * 1000) + "M";
  }

  function moneyFixedM(n) {
    return "$" + Math.round(n * 1000) + "M";
  }

  function rangeText(low, high) {
    return moneyRangeB(low) + "–" + moneyRangeB(high);
  }

  function unitLabel(unit, value) {
    if (unit === "months") return value === 1 ? "1 month" : value + " months";
    if (unit === "years") return value === 1 ? "1 year" : value + " years";
    return value === 1 ? "1 day" : value + " days";
  }

  function setActiveTab(id) {
    tabs.forEach(function (tab) {
      var active = tab.getAttribute("data-scenario-tab") === id;
      tab.setAttribute("aria-selected", active ? "true" : "false");
      tab.tabIndex = active ? 0 : -1;
    });
  }

  function fillTrack() {
    var min = Number(slider.min);
    var max = Number(slider.max);
    var val = Number(slider.value);
    var pct = max === min ? 0 : ((val - min) / (max - min)) * 100;
    slider.style.setProperty("--fill", pct + "%");
  }

  function render() {
    var scenario = scenarios[currentId];
    var calc = scenario.calc;
    var value = Number(slider.value);
    var low, high, scope, detail, caveat;

    rangeValue.textContent = unitLabel(calc.unit, value);

    if (calc.kind === "pressure") {
      low = value * calc.perDayTotalB;
      high = low;
      scope = scenario.short + " · " + unitLabel(calc.unit, value);
      resultRange.textContent = moneyB(low);
      resultDetail.textContent = "in operating costs · about " + moneyB(value * calc.perDayNewB) + " would be new or unbudgeted";
      caveat = "Point estimate, not a range. The $31M/day figure is a January 2026 snapshot and predates the latest Cuba additions and the Dec. 28 strike.";
    } else if (calc.kind === "linear") {
      var days = calc.control === "months" ? value * calc.daysPerMonth : value;
      low = calc.lowPerDayB * days;
      high = calc.highPerDayB * days + (calc.fixedHighB || 0) + (calc.fixedHighPerMonthB || 0) * (calc.control === "months" ? value : 0);
      scope = scenario.short + " · " + unitLabel(calc.unit, value);
      resultRange.textContent = rangeText(low, high);
      resultDetail.textContent = calc.control === "months"
        ? "Includes up to " + moneyFixedM((calc.fixedHighPerMonthB || 0) * value) + " for losses and damage across the period."
        : "Includes up to " + moneyFixedM(calc.fixedHighB || 0) + " for losses and damage.";
      caveat = calc.note;
    } else if (calc.kind === "invasion") {
      var years = value;
      var stabYears = Math.min(years, calc.stabilizationYears);
      var vals = [0, 1, 2].map(function (i) {
        return calc.upfrontCombatB[i] + calc.occupationPerYearB[i] * years + calc.stabilizationPerYearB[i] * stabYears + (rebuild && rebuild.checked ? calc.rebuildB[i] : 0);
      });
      low = vals[0];
      high = vals[2];
      scope = "Invasion + occupation · " + unitLabel(calc.unit, value);
      resultRange.textContent = rangeText(low, high);
      resultDetail.textContent = rebuild && rebuild.checked
        ? "Includes " + rangeText(calc.rebuildB[0], calc.rebuildB[2]) + " of rebuilding. Financing mix unspecified."
        : "Before rebuilding. Add " + rangeText(calc.rebuildB[0], calc.rebuildB[2]) + " over 10–15 years if you include it.";
      caveat = calc.note;
    }

    resultScope.textContent = scope;
    resultCaveat.textContent = caveat;
    fillTrack();
  }

  function selectScenario(id) {
    if (!scenarios[id]) return;
    currentId = id;
    var calc = scenarios[id].calc;
    slider.min = calc.min;
    slider.max = calc.max;
    slider.step = calc.step;
    slider.value = calc.default;
    slider.setAttribute("aria-valuetext", unitLabel(calc.unit, calc.default));
    rangeLabel.textContent = calc.title;
    rangeNote.textContent = calc.note;
    if (rebuildWrap) rebuildWrap.hidden = id !== "invasion";
    setActiveTab(id);
    render();
  }

  tabs.forEach(function (tab, index) {
    tab.addEventListener("click", function () {
      selectScenario(tab.getAttribute("data-scenario-tab"));
    });
    tab.addEventListener("keydown", function (event) {
      var next = null;
      if (event.key === "ArrowRight" || event.key === "ArrowDown") next = (index + 1) % tabs.length;
      if (event.key === "ArrowLeft" || event.key === "ArrowUp") next = (index - 1 + tabs.length) % tabs.length;
      if (event.key === "Home") next = 0;
      if (event.key === "End") next = tabs.length - 1;
      if (next === null) return;
      event.preventDefault();
      tabs[next].focus();
      selectScenario(tabs[next].getAttribute("data-scenario-tab"));
    });
  });

  slider.addEventListener("input", function () {
    slider.setAttribute("aria-valuetext", unitLabel(scenarios[currentId].calc.unit, Number(slider.value)));
    render();
  });
  if (rebuild) rebuild.addEventListener("change", render);

  selectScenario("pressure");
})();
