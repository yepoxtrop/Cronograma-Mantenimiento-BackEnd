import dotenv from "dotenv";

dotenv.config();

function getRequiredEnv(name: string): string {
    const value = process.env[name];

    if (!value) {
        throw new Error(`Missing required environment variable: ${name}`);
    }

    return value;
}

function getRequiredPort(name: string): number {
    const port = Number(getRequiredEnv(name));

    if (!Number.isInteger(port) || port < 1 || port > 65535) {
        throw new Error(`Environment variable ${name} must be a valid TCP port.`);
    }

    return port;
}

function getRequiredBoolean(name: string): boolean {
    const value = getRequiredEnv(name).toLowerCase();

    if (value === "true") {
        return true;
    }

    if (value === "false") {
        return false;
    }

    throw new Error(`Environment variable ${name} must be "true" or "false".`);
}

export const DATABASE_URL_INVENTORY_CORE = getRequiredEnv("DATABASE_URL_INVENTORY_CORE");
export const DATABASE_URL_RH_CORE = getRequiredEnv("DATABASE_URL_RH_CORE");

export const DATABASE_INVENTORY_CORE_USER = getRequiredEnv("DATABASE_INVENTORY_CORE_USER");
export const DATABASE_INVENTORY_CORE_HOST = getRequiredEnv("DATABASE_INVENTORY_CORE_HOST");
export const DATABASE_INVENTORY_CORE_NAME = getRequiredEnv("DATABASE_INVENTORY_CORE_NAME");
export const DATABASE_INVENTORY_CORE_PORT = getRequiredPort("DATABASE_INVENTORY_CORE_PORT");
export const DATABASE_INVENTORY_CORE_PASSWORD = getRequiredEnv("DATABASE_INVENTORY_CORE_PASSWORD");
export const DATABASE_INVENTORY_CORE_ENCRYPT = getRequiredBoolean("DATABASE_INVENTORY_CORE_ENCRYPT");
export const DATABASE_INVENTORY_CORE_CERTIFICATE = getRequiredBoolean("DATABASE_INVENTORY_CORE_CERTIFICATE");

export const DATABASE_RH_CORE_USER = getRequiredEnv("DATABASE_RH_CORE_USER");
export const DATABASE_RH_CORE_HOST = getRequiredEnv("DATABASE_RH_CORE_HOST");
export const DATABASE_RH_CORE_NAME = getRequiredEnv("DATABASE_RH_CORE_NAME");
export const DATABASE_RH_CORE_PORT = getRequiredPort("DATABASE_RH_CORE_PORT");
export const DATABASE_RH_CORE_PASSWORD = getRequiredEnv("DATABASE_RH_CORE_PASSWORD");
export const DATABASE_RH_CORE_ENCRYPT = getRequiredBoolean("DATABASE_RH_CORE_ENCRYPT");
export const DATABASE_RH_CORE_CERTIFICATE = getRequiredBoolean("DATABASE_RH_CORE_CERTIFICATE");
