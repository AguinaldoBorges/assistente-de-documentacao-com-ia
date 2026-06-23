const form = document.getElementById("question-form");
const questionInput = document.getElementById("question");
const messages = document.getElementById("messages");
const submitButton = document.getElementById("submit-button");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const question = questionInput.value.trim();

    if (!question) {
        return;
    }

    addMessage("user", "Você", question);
    questionInput.value = "";
    setLoading(true);

    const loadingMessage = addMessage("assistant", "Assistente", "Consultando a base de conhecimento...");

    try {
        const response = await fetch("/api/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ question }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Erro ao consultar o assistente.");
        }

        loadingMessage.remove();
        addMessage("assistant", "Assistente", data.answer, data.sources);
    } catch (error) {
        loadingMessage.remove();
        addMessage("assistant", "Assistente", error.message);
    } finally {
        setLoading(false);
    }
});

function addMessage(type, author, text, sources = []) {
    const message = document.createElement("div");
    message.className = `message ${type}`;

    const title = document.createElement("strong");
    title.textContent = author;

    const paragraph = document.createElement("p");
    paragraph.textContent = text;

    message.appendChild(title);
    message.appendChild(paragraph);

    if (sources && sources.length > 0) {
        message.appendChild(createSourcesList(sources));
    }

    messages.appendChild(message);
    messages.scrollTop = messages.scrollHeight;

    return message;
}

function createSourcesList(sources) {
    const wrapper = document.createElement("div");
    wrapper.className = "sources";

    const title = document.createElement("strong");
    title.textContent = "Fontes consultadas";

    const list = document.createElement("ul");

    sources.forEach((source) => {
        const item = document.createElement("li");
        item.textContent = `${source.title} (${source.source_type})`;
        list.appendChild(item);
    });

    wrapper.appendChild(title);
    wrapper.appendChild(list);

    return wrapper;
}

function setLoading(isLoading) {
    submitButton.disabled = isLoading;
    submitButton.textContent = isLoading ? "Aguarde..." : "Perguntar";
}
