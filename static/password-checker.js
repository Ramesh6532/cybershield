
function togglePassword() {
    const passwordInput = document.getElementById("passwordInput");

    if (passwordInput.type === "password") {
        passwordInput.type = "text";
    } else {
        passwordInput.type = "password";
    }
}

function checkPassword() {
    const password = document.getElementById("passwordInput").value;
    const result = document.getElementById("strengthResult");
    const message = document.getElementById("passwordMessage");
    const bar = document.getElementById("strengthBar");

    if (password.length === 0) {
        result.textContent = "Enter a password";
        result.style.color = "white";
        message.textContent = "";
        bar.style.width = "0%";
        return;
    }

    let score = 0;

    if (password.length >= 8) score++;
    if (password.length >= 12) score++;
    if (/[a-z]/.test(password)) score++;
    if (/[A-Z]/.test(password)) score++;
    if (/[0-9]/.test(password)) score++;
    if (/[^A-Za-z0-9]/.test(password)) score++;

    if (score <= 2) {
        result.textContent = "Weak Password";
        result.style.color = "red";
        bar.style.width = "30%";
        bar.style.background = "red";
        message.textContent = "Try a longer password with a mix of characters.";

    } else if (score <= 4) {
        result.textContent = "Medium Password";
        result.style.color = "orange";
        bar.style.width = "65%";
        bar.style.background = "orange";
        message.textContent = "Your password could be stronger. Try adding more variety.";

    } else {
        result.textContent = "Strong Password";
        result.style.color = "lightgreen";
        bar.style.width = "100%";
        bar.style.background = "lightgreen";
        message.textContent = "Good result! Consider using a unique password.";
    }
}
document.getElementById("togglePasswordButton").addEventListener("click", togglePassword);
document.getElementById("checkPasswordButton").addEventListener("click", checkPassword);