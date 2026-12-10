"use strict";

const status = document.getElementById("scenario-status");
const historyList = document.getElementById("scenario-history");
const refresh = document.getElementById("scenario-refresh");
const links = document.getElementById("scenario-links");
const clock = new Intl.DateTimeFormat("pl-PL", {
  dateStyle: "short", timeStyle: "medium", timeZone: "Europe/Warsaw",
});
const labels = {
  new: "Ogłoszono komunikat",
  updated: "Zmieniono komunikat",
  cancelled: "Odwołano komunikat",
};

async function read(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error("Błąd odczytu");
  return response.json();
}

async function update() {
  if (refresh.dataset.busy) return;
  refresh.dataset.busy = "true";
  try {
    const { scenario, scenario_error: failed } = await read("/api/community");
    if (!scenario) throw new Error("Brak scenariusza");
    const query = new URLSearchParams({ event_id: scenario.event_id });
    const jsonUrl = "/api/v1/history?" + query;
    const history = await read(jsonUrl);
    const latest = await read("/api/community");
    if (latest.scenario?.run_id !== scenario.run_id || latest.scenario?.step !== scenario.step) return;
    let message = scenario.stage + ". Czas symulacji " + clock.format(new Date(scenario.simulated_at)) + ".";
    if (failed || !scenario.complete) {
      message += " Wyświetlam dane z ostatniego kompletnego odczytu z " +
        clock.format(new Date(scenario.last_complete_at)) + ".";
    }
    if (status.textContent !== message) status.textContent = message;
    historyList.replaceChildren(...history.items.slice().reverse().map((entry) => {
      const row = document.createElement("li");
      const after = entry.after || {};
      const label = labels[entry.action] || entry.action;
      const dates = after.start_at && after.stop_at ?
        " Termin od " + clock.format(new Date(after.start_at)) + " do " +
        clock.format(new Date(after.stop_at)) + "." : "";
      const explanation = after.match_explanation?.basis === "proximity" ?
        " Dopasowanie opiera się na bliskości orientacyjnego punktu. Sprawdź, czy podany zasięg obejmuje obiekt." : "";
      row.textContent = label + ". Zapis " + clock.format(new Date(entry.recorded_at)) + "." + dates + explanation;
      return row;
    }));
    document.getElementById("scenario-object").href = "/?" + new URLSearchParams({ object: scenario.object_id, view: "objects" });
    document.getElementById("scenario-json").href = jsonUrl;
    document.getElementById("scenario-csv").href = "/api/v1/export.csv?dataset=history&" + query;
    links.hidden = false;
  } catch {
    status.textContent = "Nie udało się odczytać symulacji. Wybierz Odśwież, aby ponowić próbę.";
  } finally {
    delete refresh.dataset.busy;
  }
}

refresh.addEventListener("click", update);
update();
setInterval(update, 5000);
