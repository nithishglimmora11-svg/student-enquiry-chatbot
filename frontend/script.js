
const registrationForm = document.getElementById("registrationForm");

const chatSection = document.getElementById("chatSection");

const chatForm = document.getElementById("chatForm");

const messageInput = document.getElementById("messageInput");

const chatMessages = document.getElementById("chatMessages");

const welcomeMessage = document.getElementById("welcomeMessage");

const endSessionButton = document.getElementById("endSessionButton");

let studentId = sessionStorage.getItem("student_id");


// Common API request function
async function apiRequest(url, options = {}) {

    const response = await fetch(url, options);

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || "Something went wrong");
    }

    return data;
}


// Display message in chat window
function displayMessage(message, type) {

    const messageElement = document.createElement("div");

    messageElement.classList.add("message", type);

    messageElement.textContent = message;

    chatMessages.appendChild(messageElement);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// Show chat section
function showChat(name) {

    registrationForm.hidden = true;

    chatSection.hidden = false;

    welcomeMessage.textContent = `Welcome, ${name}!`;

}


// Load previous conversation
async function loadHistory() {

    const messages = await apiRequest(
        `/api/students/${studentId}/messages`
    );

    chatMessages.innerHTML = "";

    messages.forEach((message) => {

        displayMessage(message.user_message, "user-message");

        displayMessage(message.bot_response, "bot-message");

    });

}


// Register student
registrationForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const studentData = {

        name: document.getElementById("studentName").value.trim(),

        course: document.getElementById("studentCourse").value.trim(),

        location: document.getElementById("studentLocation").value.trim() || null

    };

    try {

        const data = await apiRequest("/api/students", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(studentData)

        });

        studentId = data.student_id;

        sessionStorage.setItem("student_id", studentId);

        sessionStorage.setItem("student_name", data.name);

        showChat(data.name);

        displayMessage(
            `Hello ${data.name}! How can I help you with your student enquiry?`,
            "bot-message"
        );

    } catch (error) {

        alert(error.message);

    }

});


// Send message to chatbot
chatForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message || !studentId) {
        return;
    }

    displayMessage(message, "user-message");

    messageInput.value = "";

    try {

        const data = await apiRequest("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                student_id: Number(studentId),

                message: message

            })

        });

        displayMessage(data.bot_response, "bot-message");

    } catch (error) {

        displayMessage(error.message, "bot-message");

    }

});


// End current browser session
endSessionButton.addEventListener("click", () => {

    sessionStorage.removeItem("student_id");

    sessionStorage.removeItem("student_name");

    studentId = null;

    chatMessages.innerHTML = "";

    chatSection.hidden = true;

    registrationForm.hidden = false;

    registrationForm.reset();

});


// Restore student session after page reload
async function restoreSession() {

    if (!studentId) {
        return;
    }

    try {

        const student = await apiRequest(
            `/api/students/${studentId}`
        );

        showChat(student.name);

        await loadHistory();

    } catch (error) {

        sessionStorage.removeItem("student_id");

        sessionStorage.removeItem("student_name");

        studentId = null;

        registrationForm.hidden = false;

        chatSection.hidden = true;

    }

}


// Run session restoration when page loads
restoreSession();
