const form = document.getElementById("editForm");

form.addEventListener("submit", (e) => {
    e.preventDefault();

    const data = Object.fromEntries(
        new FormData(form).entries()
    );

    fetch("", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(data),
    })
    .then(response => response.json())
    .then(data => {
        window.location.href = "/";
    });
});