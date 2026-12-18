// =====================================
// AI Network Security Visualizer
// script.js
// =====================================

// Page Loaded
document.addEventListener("DOMContentLoaded", function () {

    console.log("AI Network Security Visualizer Loaded");

    // Animate Cards
    const cards = document.querySelectorAll(".card");

    cards.forEach((card, index) => {

        card.style.opacity = "0";

        setTimeout(() => {

            card.style.transition = "0.6s";
            card.style.opacity = "1";

        }, index * 150);

    });

});


// ===============================
// File Upload Preview
// ===============================

const fileInput = document.querySelector("input[type='file']");

if (fileInput) {

    fileInput.addEventListener("change", function () {

        const fileName = this.files[0].name;

        alert("Selected File:\n\n" + fileName);

    });

}


// ===============================
// Upload Validation
// ===============================

function validateUpload() {

    const input = document.querySelector("input[type='file']");

    if (!input.value) {

        alert("Please select a CSV or TXT file.");

        return false;

    }

    return true;

}


// ===============================
// Loading Animation
// ===============================

const uploadForm = document.querySelector("form");

if (uploadForm) {

    uploadForm.addEventListener("submit", function () {

        const button = document.querySelector("button[type='submit']");

        button.innerHTML = "Predicting...";

        button.disabled = true;

    });

}


// ===============================
// Dashboard Welcome
// ===============================

function welcomeMessage() {

    console.log("Dashboard Loaded Successfully");

}


// ===============================
// Smooth Scroll
// ===============================

document.querySelectorAll("a[href^='#']").forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        e.preventDefault();

        document.querySelector(this.getAttribute("href")).scrollIntoView({

            behavior: "smooth"

        });

    });

});


// ===============================
// Button Hover Effect
// ===============================

const buttons = document.querySelectorAll(".btn");

buttons.forEach(button => {

    button.addEventListener("mouseover", function () {

        this.style.transform = "scale(1.05)";

    });

    button.addEventListener("mouseout", function () {

        this.style.transform = "scale(1)";

    });

});


// ===============================
// Success Notification
// ===============================

function showSuccess(message) {

    alert(message);

}


// ===============================
// Prediction Status
// ===============================

function predictionStatus(status) {

    if (status === "Attack") {

        console.log("⚠ Attack Detected");

    }

    else {

        console.log("✅ Normal Traffic");

    }

}