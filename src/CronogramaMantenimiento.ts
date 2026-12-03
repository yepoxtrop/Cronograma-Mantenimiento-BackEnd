import { app } from "./app";
import fs from "fs/promises";
import path from "path";

async function startServer() {
    await Promise.all([
        fs.mkdir(path.resolve('.reports', 'xlsx'), { recursive: true }),
        fs.mkdir(path.resolve('.reports', 'pdf'), { recursive: true }),
        fs.mkdir(path.resolve('.logs'), { recursive: true })
    ]);

    app.listen(3000, () => {
        console.log("Server is running on port 3000");
    });
}

void startServer().catch((error: unknown) => {
    console.error('No se pudo iniciar el servidor:', error);
    process.exitCode = 1;
});