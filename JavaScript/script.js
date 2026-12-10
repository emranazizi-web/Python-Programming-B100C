// Login: check that both boxes are filled in
var loginForm = document.getElementById("login-form");

if (loginForm) {
    loginForm.addEventListener("submit", function (event) {
        var username = document.getElementById("username").value.trim();
        var password = document.getElementById("password").value.trim();

        if (username === "" || password === "") {
            event.preventDefault();
            document.getElementById("error-message").textContent =
                "Please enter your User ID and password.";
        }
    });
}

// Course page: confirm before removing a student
var removeButtons = document.querySelectorAll(".remove-button");

for (var i = 0; i < removeButtons.length; i++) {
    removeButtons[i].addEventListener("click", function (event) {
        if (!confirm("Are you sure you want to remove this student from the course?")) {
            event.preventDefault();
        }
    });
}

// Course page: date box
var dateInput = document.getElementById("date");

if (dateInput) {
    var today = new Date();
    var month = String(today.getMonth() + 1).padStart(2, "0");
    var day = String(today.getDate()).padStart(2, "0");
    var todayText = today.getFullYear() + "-" + month + "-" + day;

    dateInput.max = todayText;

    // Reload the page for the chosen date
    dateInput.addEventListener("change", function () {
        if (dateInput.value >= "2000-01-01") {
            window.location = "?date=" + dateInput.value;
        }
    });
}
