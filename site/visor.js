"use strict";
// Visor del cuestionario: filtra las filas por estado. Sin JavaScript se ve la tabla completa.
(function () {
  const caja = document.querySelector(".filtros");
  if (!caja) return;
  caja.hidden = false;
  const filas = [...document.querySelectorAll("#tabla-cuestionario tbody tr")];
  const estado = document.getElementById("filtro-estado");
  caja.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    caja.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    const f = b.dataset.filtro;
    let n = 0;
    for (const tr of filas) { const ver = f === "todas" || tr.dataset.estado === f; tr.hidden = !ver; n += ver; }
    estado.textContent = estado.dataset.plantilla.replace("{n}", n);
  });
})();
