/* Generated from cost-model.json by build_site.py. */
window.COST_MODEL = {
  "name": "The 90-Mile Ledger Cost Model",
  "version": "1.0",
  "updated": "2026-12-28",
  "currency": "2026 US dollars, rounded, undiscounted",
  "purpose": "A transparent order-of-magnitude scorecard, not a forecast or an official estimate.",
  "warning": "These ranges are planning cells built from public benchmarks. They are not based on a U.S. government cost estimate for a Cuba operation. Change the assumptions and the totals change.",
  "confidence_scale": {
    "A": "Primary record or audited figure",
    "B": "Credible outside estimate, with a stated method",
    "C": "Dated snapshot or partial estimate",
    "D": "Illustrative model with wide uncertainty",
    "F": "Highly speculative; assumptions dominate"
  },
  "receipts": [
    {
      "id": "regional-floor",
      "label": "Regional operations, Aug. 1, 2025–Mar. 31, 2026",
      "amount": 4.7,
      "unit": "billion",
      "display": "$4.7B+",
      "note": "Floor estimate for Operations Southern Spear and Absolute Resolve across Venezuela, the Caribbean and Eastern Pacific. Not Cuba-only. Excludes long-term veterans costs.",
      "source": "s15",
      "confidence": "B"
    },
    {
      "id": "southern-spear-obligations",
      "label": "FY2026 USSOUTHCOM obligations for Operation Southern Spear",
      "amount": 0.8357,
      "unit": "billion",
      "display": "$835.7M",
      "note": "Obligations specifically reported for OSS. A narrower accounting than total operating cost; not comparable dollar-for-dollar with the floor above.",
      "source": "s28",
      "confidence": "B"
    },
    {
      "id": "posture-day",
      "label": "Caribbean force posture, per day",
      "amount": 31,
      "unit": "million",
      "display": "$31M/day",
      "note": "CSIS estimate of operating costs for forces engaged in the Venezuela campaign as of January 2026: $28M already budgeted and $3M unbudgeted. Predates the latest Cuba additions.",
      "source": "s17",
      "confidence": "C"
    },
    {
      "id": "grid-generation",
      "label": "Repair Cuba’s electricity generation capacity",
      "amount": 6.612,
      "unit": "billion",
      "display": "$6.612B",
      "note": "Cuba Study Group estimate for generation capacity alone; broader grid recovery may cost more. Not a U.S. taxpayer estimate.",
      "source": "s27",
      "confidence": "B"
    },
    {
      "id": "stabilization",
      "label": "Stabilization, up to 4 years",
      "amount": 10,
      "unit": "billion",
      "display": "up to $10B",
      "note": "Estimate cited by the Atlantic Council. Covers stabilization, not reconstruction. Financing mix unspecified.",
      "source": "s9",
      "confidence": "C"
    },
    {
      "id": "reconstruction",
      "label": "Reconstruction, 10–15 years",
      "amount": 375,
      "unit": "billion",
      "display": "up to $375B",
      "note": "Up to $375B over 15 years is the high-end estimate cited by the Atlantic Council; a $275B–$375B range over 10–15 years was reported from an experts’ discussion. Financing mix unspecified.",
      "source": "s9,s29",
      "confidence": "C"
    },
    {
      "id": "iran-total",
      "label": "2026 Iran war, additional DoD cost",
      "amount": 40,
      "unit": "billion",
      "display": "≈$40B",
      "note": "CSIS estimate, with a $34B–$42B range. A much larger, 39-day air war. Used only as a scale benchmark.",
      "source": "s21",
      "confidence": "C"
    },
    {
      "id": "post-911",
      "label": "Post-9/11 wars through FY2022",
      "amount": 8,
      "unit": "trillion",
      "display": "$8T",
      "note": "Brown University Costs of War estimate of funds spent or obligated, including future veterans care. Omits some macroeconomic and opportunity costs.",
      "source": "s22",
      "confidence": "B"
    }
  ],
  "scenarios": [
    {
      "id": "pressure",
      "tab": "Pressure, continued",
      "short": "Pressure",
      "rangeDisplay": "$31M / day",
      "horizonDisplay": "per day · mostly already budgeted",
      "summary": "Keep the ships, aircraft and exercises in place. About $28M/day was already in the defense budget; about $3M/day was unbudgeted and must be found elsewhere or appropriated.",
      "includes": [
        "Ships and aircraft operating costs",
        "Personnel costs for engaged units",
        "10% higher-tempo increment"
      ],
      "notIncluded": [
        "Latest Cuba reinforcement",
        "Strategic opportunity cost",
        "Veterans care and interest"
      ],
      "basis": "CSIS estimate for forces engaged in the Venezuela campaign, Jan. 15, 2026. A dated snapshot; force levels have changed since.",
      "confidence": "C",
      "confidenceLabel": "Dated outside estimate",
      "calc": {
        "kind": "pressure",
        "control": "days",
        "min": 30,
        "max": 730,
        "step": 1,
        "default": 365,
        "unit": "days",
        "title": "How long does the pressure last?",
        "perDayTotalB": 0.031,
        "perDayNewB": 0.003,
        "note": "Linear annualization of the January 2026 snapshot. It excludes the latest additions and the costs of the Dec. 28 strike."
      }
    },
    {
      "id": "limited",
      "tab": "Limited strike",
      "short": "Limited strike",
      "rangeDisplay": "$0.3B–$1.0B",
      "horizonDisplay": "7–14 days · no ground troops",
      "summary": "A short “warning shot” against a restricted target list. Munitions and flying hours dominate. The wider and longer the target list, the closer the bill gets to $1 billion.",
      "includes": [
        "3–15 targets a day, for 7–14 days",
        "1.3 weapons per target",
        "Half long-range missiles ($2.6M each), half cheap precision bombs",
        "Existing posture’s $31M/day operating cost",
        "Up to $200M for losses and damage"
      ],
      "notIncluded": [
        "A ground invasion",
        "Occupation or reconstruction",
        "Retaliation, veterans care or interest"
      ],
      "basis": "Our illustrative cell. Munition unit costs from CSIS; weapon-to-target ratio from its 2026 Iran analyses. No official Cuba strike-cost estimate exists publicly.",
      "confidence": "D",
      "confidenceLabel": "Illustrative model",
      "calc": {
        "kind": "linear",
        "control": "days",
        "min": 7,
        "max": 14,
        "step": 1,
        "default": 10,
        "unit": "days",
        "title": "How many days of limited strikes?",
        "lowPerDayB": 0.036226,
        "highPerDayB": 0.05713,
        "fixedHighB": 0.2,
        "note": "Range grows linearly inside the 7–14 day window. A planning cell built before the Dec. 28 strike — not the actual cost of that operation. This is not a forecast."
      }
    },
    {
      "id": "airwar",
      "tab": "Sustained air campaign",
      "short": "Air war",
      "rangeDisplay": "$3B–$14B",
      "horizonDisplay": "first 30 days · no ground troops",
      "summary": "A month of strikes on air defenses, drone facilities and military targets. Far smaller than the 2026 Iran air war—but a much bigger bill than a one-week raid.",
      "includes": [
        "40–250 targets a day for 30 days",
        "1.3 weapons per target",
        "Half long-range missiles, half cheap precision bombs",
        "Existing posture’s $31M/day operating cost",
        "Up to $250M a month for losses and damage"
      ],
      "notIncluded": [
        "Occupation or reconstruction",
        "A wider regional war",
        "Retaliation, veterans care or interest"
      ],
      "basis": "Our illustrative cell. For scale: CSIS estimated the much larger, 39-day Iran air war cost about $40B. It reports Iran used 300–500 targets a day after the opening phase.",
      "confidence": "D",
      "confidenceLabel": "Illustrative model",
      "calc": {
        "kind": "linear",
        "control": "months",
        "min": 1,
        "max": 12,
        "step": 1,
        "default": 1,
        "unit": "months",
        "title": "How many months of air war?",
        "daysPerMonth": 30,
        "lowPerDayB": 0.10068,
        "highPerDayB": 0.4665,
        "fixedHighPerMonthB": 0.25,
        "note": "Holds the daily tempo constant. Real campaigns surge and slow; this cannot model escalation."
      }
    },
    {
      "id": "invasion",
      "tab": "Invasion + occupation",
      "short": "Invasion",
      "rangeDisplay": "$25B–$150B",
      "horizonDisplay": "first 12 months · before rebuilding",
      "summary": "Combat, then a U.S.-led security occupation and civilian stabilization. The fighting may be quick. The bill is not. Rebuilding is a separate, longer ledger.",
      "includes": [
        "$15B–$87.5B for combat and deployment",
        "25,000–150,000 occupation troops: $10B–$60B a year",
        "Up to $2.5B a year in stabilization for four years",
        "Rebuilding shown separately: $275B–$375B over 10–15 years"
      ],
      "notIncluded": [
        "Most long-term veterans care",
        "Borrowing interest",
        "Death, injury and displacement",
        "Who actually pays the reconstruction bill"
      ],
      "basis": "Our illustrative cell from inflation-adjusted 2003 Iraq planning ranges (CRS/CBO) and Atlantic Council-cited Cuba stabilization and reconstruction estimates. Not a Cuba-specific operational plan.",
      "confidence": "F",
      "confidenceLabel": "Highly speculative",
      "calc": {
        "kind": "invasion",
        "control": "years",
        "min": 1,
        "max": 10,
        "step": 1,
        "default": 1,
        "unit": "years",
        "title": "How long does the occupation last?",
        "upfrontCombatB": [
          15,
          45,
          87.5
        ],
        "occupationPerYearB": [
          10,
          30,
          60
        ],
        "stabilizationPerYearB": [
          0,
          2.5,
          2.5
        ],
        "stabilizationYears": 4,
        "rebuildB": [
          275,
          325,
          375
        ],
        "note": "One upfront combat cost, then recurring occupation and stabilization. Rebuilding is optional and runs longer than the occupation slider."
      }
    }
  ],
  "post_strike_note": "No numerical change after the Dec. 28, 2026 U.S. strike on Havana. No official actual cost for that strike was available when this file was updated; the limited-strike range is a pre-strike planning cell, not the actual bill."
};
