document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".nav-links");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }

  const button = document.getElementById("calculate-rpm");
  if (button) {
    const vcInput = document.getElementById("vc");
    const diameterInput = document.getElementById("diameter");
    const result = document.getElementById("rpm-result");
    const formula = document.getElementById("rpm-formula");

    const calculate = () => {
      const vc = Number(vcInput.value);
      const diameter = Number(diameterInput.value);
      if (!Number.isFinite(vc) || !Number.isFinite(diameter) || vc <= 0 || diameter <= 0) {
        result.textContent = "Periksa input";
        formula.textContent = "Vc dan diameter harus lebih besar dari 0.";
        return;
      }
      const rpm = (1000 * vc) / (Math.PI * diameter);
      result.textContent = Math.round(rpm).toLocaleString("id-ID") + " RPM";
      formula.textContent = "n = (1000 × " + vc + ") / (π × " + diameter + ")";
    };
    button.addEventListener("click", calculate);
    vcInput.addEventListener("input", calculate);
    diameterInput.addEventListener("input", calculate);
  }
});
