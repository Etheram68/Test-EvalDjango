const box = document.querySelector("#profile");
const refreshBtn = document.querySelector("#refresh");
const usersBtn = document.querySelector("#load-users");
const usersList = document.querySelector("#users");

refreshBtn.addEventListener("click", async () => {
  refreshBtn.disabled = true;
  box.setAttribute("aria-busy", "true");
  try {
    const response = await fetch(refreshBtn.dataset.url, {
      method: "POST",
      headers: { "X-CSRFToken": refreshBtn.dataset.csrf },
    });
    // Fragment rendu et échappé par Django : sûr à injecter.
    box.innerHTML = await response.text();
  } catch {
    box.textContent = "Erreur réseau, réessayez.";
  } finally {
    box.removeAttribute("aria-busy");
    refreshBtn.disabled = false;
  }
});

usersBtn.addEventListener("click", async () => {
  usersBtn.disabled = true;
  try {
    const response = await fetch(usersBtn.dataset.url);
    if (!response.ok) throw new Error(response.status);
    const { results } = await response.json();
    usersList.replaceChildren(
      ...results.map((u) => {
        const li = document.createElement("li");
        li.textContent = `${u.last_name} ${u.first_name} (${u.age} ans)`; // jamais innerHTML
        return li;
      }),
    );
    usersList.hidden = false;
  } catch {
    usersList.textContent = "Impossible de charger la liste.";
    usersList.hidden = false;
  } finally {
    usersBtn.disabled = false;
  }
});
