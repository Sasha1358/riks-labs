const express = require("express");
const app = express();
// Читаємо порт зі змінної середовища або використовуємо 4000
const PORT = process.env.APP_PORT || 4000;

app.get("/", (req, res) => {
    res.send(`<h1>Hello from my custom Node.js Docker image! Running on port ${PORT}</h1>`);
});

app.get("/about", (req, res) => {
    res.send("<h2>This is a simple Express app running in Docker</h2>");
});

app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});